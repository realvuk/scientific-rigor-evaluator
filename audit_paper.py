#!/usr/bin/env python3
"""Standalone CLI for the Scientific Rigor Evaluator Skill (v2.0).

Supports all 4 operating modes using native PDF input via `google-genai`:
  1. Single Audit (Passes 1-4):
       python audit_paper.py draft.pdf --venue ACL/EMNLP
  2. Multi-Reviewer Ensemble + Area Chair Meta-Review:
       python audit_paper.py draft.pdf --venue NeurIPS --ensemble 3
  3. Blind Side-by-Side (SxS) Draft Comparison (v1 vs. v2):
       python audit_paper.py --sxs draft_v1.pdf draft_v2.pdf --venue ACL/EMNLP
  4. Grounded Rebuttal-via-Revision (LaTeX + experimental_log.md):
       python audit_paper.py draft.pdf --venue ACL/EMNLP --revise paper.tex --exp-log exp_log.md [--bib refs.bib]
"""

from __future__ import annotations

import argparse
import os
import random
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from google import genai
from google.genai import types

SKILL_PATH = Path(__file__).resolve().parent / "SKILL.md"
INLINE_MAX_BYTES = 18 * 1024 * 1024


def strip_frontmatter(md_text: str) -> str:
    if md_text.startswith("---"):
        parts = md_text.split("---", 2)
        if len(parts) == 3:
            return parts[2].strip()
    return md_text.strip()


def prepare_pdf_part(client: genai.Client, pdf_path: Path) -> tuple[object, object | None]:
    """Return (content_part, uploaded_file_or_None) using inline bytes <=18MB or File API."""
    if pdf_path.stat().st_size <= INLINE_MAX_BYTES:
        return types.Part.from_bytes(data=pdf_path.read_bytes(), mime_type="application/pdf"), None
    print(f"Uploading {pdf_path.name} to Gemini File API...")
    uploaded = client.files.upload(file=str(pdf_path))
    while getattr(uploaded.state, "name", str(uploaded.state)) == "PROCESSING":
        time.sleep(2)
        uploaded = client.files.get(name=uploaded.name)
    return uploaded, uploaded


def cleanup_uploaded(client: genai.Client, uploaded_files: list[object | None]) -> None:
    for uf in uploaded_files:
        if uf is not None:
            try:
                client.files.delete(name=uf.name)
            except Exception:
                pass


def venue_directive(venue: str) -> str:
    if venue != "auto":
        return f"Activate Venue Toggle `[VENUE: {venue}]`."
    return (
        "Infer the appropriate Venue Toggle (`[VENUE: ACL/EMNLP]` or `[VENUE: NeurIPS]`) "
        "from the manuscript's domain and declare it explicitly at the top."
    )


def run_single_audit(
    client: genai.Client,
    model: str,
    skill_body: str,
    pdf_part: object,
    venue: str,
    include_pass4: bool,
    temperature: float = 0.2,
) -> str:
    pass_str = (
        "Passes 1–4 (Framing & Lit Synthesis, Scientific Rigor & Evidence, Claim-Evidence Calibration, "
        "and Pass 4 Visual-Text Fidelity & Layout Gate)"
        if include_pass4
        else "Passes 1–3 (Framing & Lit Synthesis, Scientific Rigor & Evidence, and Claim-Evidence Calibration; mark Pass 4 as Skipped)"
    )
    prompt = (
        f"Execute **Mode A (Full Audit)**. {venue_directive(venue)} "
        f"Run {pass_str} strictly on the attached manuscript PDF, apply all anti-inflation caps, "
        f"and output the full Actionable Revision Output Template including Clarifying Reviewer Questions "
        f"and P0/P1/P2 revisions."
    )
    resp = client.models.generate_content(
        model=model,
        contents=[pdf_part, prompt],
        config=types.GenerateContentConfig(
            system_instruction=skill_body,
            temperature=temperature,
            max_output_tokens=16384,
        ),
    )
    return (resp.text or "").strip()


def run_ensemble_meta_review(
    client: genai.Client,
    model: str,
    skill_body: str,
    pdf_part: object,
    venue: str,
    include_pass4: bool,
    k: int,
) -> str:
    print(f"Running {k} independent reviewer audits in parallel on `{model}`...")
    with ThreadPoolExecutor(max_workers=min(k, 4)) as pool:
        futs = [
            pool.submit(
                run_single_audit,
                client,
                model,
                skill_body,
                pdf_part,
                venue,
                include_pass4,
                0.65,
            )
            for _ in range(k)
        ]
        reviews = [f.result() for f in futs]

    print("Synthesizing Area Chair Meta-Review across ensemble...")
    joined = "\n\n".join(
        f"=== INDEPENDENT REVIEWER {i + 1}/{k} ===\n{rev}" for i, rev in enumerate(reviews)
    )
    ac_prompt = (
        f"Execute **Mode D (Ensemble + Area Chair Meta-Review)**. {venue_directive(venue)}\n"
        f"You are an experienced Area Chair aggregating {k} independent blind audits of the same "
        f"manuscript (each performed under our empirically grounded skill rubric).\n\n"
        f"1. Reconcile score discrepancies by averaging/calibrating Pass 1–3 scores and verifying "
        f"all anti-inflation caps.\n"
        f"2. Highlight consensus P0/P1 findings (flagged by >=2 reviewers) vs. single-reviewer observations.\n"
        f"3. Synthesize the strongest 4–6 Clarifying Reviewer Questions for author rebuttal.\n"
        f"4. Output ONE unified report following the exact Actionable Revision Output Template, "
        f"plus a brief 'Reviewer Agreement Summary' table showing individual reviewer scores.\n\n"
        f"{joined}"
    )
    resp = client.models.generate_content(
        model=model,
        contents=ac_prompt,
        config=types.GenerateContentConfig(
            system_instruction=skill_body,
            temperature=0.2,
            max_output_tokens=16384,
        ),
    )
    return (resp.text or "").strip()


def run_sxs_comparison(
    client: genai.Client,
    model: str,
    skill_body: str,
    pdf1: Path,
    pdf2: Path,
    venue: str,
) -> str:
    # Randomly blind order to prevent position bias
    swapped = random.choice([False, True])
    first_path, second_path = (pdf2, pdf1) if swapped else (pdf1, pdf2)

    p1_part, u1 = prepare_pdf_part(client, first_path)
    p2_part, u2 = prepare_pdf_part(client, second_path)
    try:
        prompt = (
            f"Execute **Mode C (Blind Side-by-Side SxS Draft Comparison)**. {venue_directive(venue)}\n"
            f"Two anonymized manuscript drafts are attached in arbitrary order: **Draft A** (first PDF) "
            f"and **Draft B** (second PDF). Do NOT base your judgment on length or ordering.\n\n"
            f"1. Evaluate Draft A and Draft B independently across Passes 1–4 (Framing & Lit Synthesis, "
            f"Page Budget Discipline, Scientific Rigor & Error Analysis, Claim-Evidence Calibration, "
            f"and Visual/Layout Polish).\n"
            f"2. Provide a side-by-side comparison table with Pass 1–3 scores and 0–100 Composite Scores "
            f"for both Draft A and Draft B.\n"
            f"3. Detail concrete improvements and regressions between the two drafts.\n"
            f"4. End with an explicit **Winner: Draft A | Draft B | Tie** verdict."
        )
        resp = client.models.generate_content(
            model=model,
            contents=["Draft A:", p1_part, "Draft B:", p2_part, prompt],
            config=types.GenerateContentConfig(
                system_instruction=skill_body,
                temperature=0.2,
                max_output_tokens=16384,
            ),
        )
    finally:
        cleanup_uploaded(client, [u1, u2])

    header = (
        f"<!-- Blind Order Key: Draft A = {first_path.name} | Draft B = {second_path.name} -->\n"
        f"# Side-by-Side Comparison (`{pdf1.name}` vs. `{pdf2.name}`)\n\n"
        f"- **Blind Key:** `Draft A` = `{first_path.name}` | `Draft B` = `{second_path.name}`\n\n"
    )
    return header + (resp.text or "").strip()


def run_grounded_revision(
    client: genai.Client,
    model: str,
    skill_body: str,
    pdf_part: object,
    audit_report: str,
    tex_path: Path,
    exp_log_path: Path,
    bib_path: Path | None,
    venue: str,
) -> tuple[str, str]:
    tex_src = tex_path.read_text(encoding="utf-8")
    exp_log = exp_log_path.read_text(encoding="utf-8")
    bib_block = (
        f"\n\n### ALLOWED BIBLIOGRAPHY (`{bib_path.name}`)\n```bibtex\n{bib_path.read_text(encoding='utf-8')}\n```"
        if bib_path and bib_path.exists()
        else "\n\n*(No external `.bib` provided: preserve existing `\\cite{...}` keys only; do not invent new keys.)*"
    )

    prompt = (
        f"Execute **Mode B (Grounded Rebuttal-via-Revision)**. {venue_directive(venue)}\n"
        f"Revise `paper.tex` to address the P0/P1/P2 audit findings and Clarifying Reviewer Questions below, "
        f"strictly grounded in `experimental_log.md` and the attached PDF.\n\n"
        f"HARD RULES:\n"
        f"- NEVER invent numbers, results, statistical tests, or citations not present in `experimental_log.md` or the existing paper/bib.\n"
        f"- Log any requested new experiments/ablations not in `experimental_log.md` under `deferred_experiments` in the worklog.\n"
        f"- Preserve existing strengths and KEEP/SHARPEN specific methodological limitations.\n"
        f"- Output EXACTLY two fenced blocks in order: (1) ```json ... ``` edit worklog, (2) ```latex ... ``` COMPLETE revised `paper.tex`.\n\n"
        f"### AUDIT REPORT TO ADDRESS\n{audit_report}\n\n"
        f"### GROUND-TRUTH EXPERIMENTAL LOG (`{exp_log_path.name}`)\n```markdown\n{exp_log}\n```"
        f"{bib_block}\n\n"
        f"### CURRENT LATEX SOURCE (`{tex_path.name}`)\n```latex\n{tex_src}\n```"
    )
    resp = client.models.generate_content(
        model=model,
        contents=[pdf_part, prompt],
        config=types.GenerateContentConfig(
            system_instruction=skill_body,
            temperature=0.2,
            max_output_tokens=32768,
        ),
    )
    text = (resp.text or "").strip()

    json_m = re.search(r"```json\s*(.*?)\s*```", text, re.S)
    tex_m = re.search(r"```latex\s*(.*?)\s*```", text, re.S)
    worklog = json_m.group(1).strip() if json_m else "{}"
    revised_tex = tex_m.group(1).strip() if tex_m else text
    return worklog, revised_tex


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit, compare, or revise a scientific manuscript using Scientific Rigor Evaluator v2.0."
    )
    parser.add_argument("pdf", nargs="?", type=Path, help="Path to manuscript PDF (omit when using --sxs).")
    parser.add_argument(
        "--venue",
        choices=["ACL/EMNLP", "NeurIPS", "auto"],
        default="auto",
        help="Venue Toggle to activate (default: auto-detect).",
    )
    parser.add_argument(
        "--model",
        default="gemini-3.6-flash",
        help="Gemini model ID (e.g., gemini-3.6-flash or gemini-4-neon).",
    )
    parser.add_argument(
        "--no-pass4",
        action="store_true",
        help="Skip Pass 4 (Visual-Text Fidelity & Layout Gate).",
    )
    parser.add_argument(
        "--ensemble",
        type=int,
        default=1,
        help="Number of independent reviewer audits to aggregate via Area Chair Meta-Review (default: 1; try 3).",
    )
    parser.add_argument(
        "--sxs",
        nargs=2,
        metavar=("DRAFT_V1_PDF", "DRAFT_V2_PDF"),
        type=Path,
        default=None,
        help="Run blind Side-by-Side (SxS) comparison of two PDF drafts.",
    )
    parser.add_argument(
        "--revise",
        type=Path,
        default=None,
        help="Optional Mode B: path to `paper.tex` to apply grounded P0/P1/P2 revisions after auditing.",
    )
    parser.add_argument(
        "--exp-log",
        type=Path,
        default=None,
        help="Required with --revise: path to ground-truth `experimental_log.md`.",
    )
    parser.add_argument(
        "--bib",
        type=Path,
        default=None,
        help="Optional with --revise: path to allowed `references.bib` or `citation_map.json`.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output Markdown path (default: <pdf_stem>_audit.md or sxs_comparison.md).",
    )
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: Set GEMINI_API_KEY in your environment first.", file=sys.stderr)
        sys.exit(1)

    skill_body = strip_frontmatter(SKILL_PATH.read_text(encoding="utf-8"))
    client = genai.Client(api_key=api_key)
    t0 = time.perf_counter()

    # Mode C: Side-by-Side
    if args.sxs:
        p1, p2 = args.sxs
        for p in (p1, p2):
            if not p.exists():
                print(f"ERROR: File not found: {p}", file=sys.stderr)
                sys.exit(1)
        print(f"Running blind SxS comparison: `{p1.name}` vs. `{p2.name}` on `{args.model}`...")
        report = run_sxs_comparison(client, args.model, skill_body, p1, p2, args.venue)
        out_path = args.out or Path(f"sxs_{p1.stem}_vs_{p2.stem}.md")
        out_path.write_text(report + "\n", encoding="utf-8")
        print(f"Done in {time.perf_counter() - t0:.1f}s -> saved SxS report to {out_path}")
        return

    if not args.pdf or not args.pdf.exists():
        print("ERROR: Provide an existing manuscript PDF path (or use `--sxs v1.pdf v2.pdf`).", file=sys.stderr)
        sys.exit(1)

    if args.revise and (not args.exp_log or not args.exp_log.exists()):
        print("ERROR: `--revise` requires `--exp-log <experimental_log.md>` to prevent hallucinations.", file=sys.stderr)
        sys.exit(1)

    pdf_part, uploaded = prepare_pdf_part(client, args.pdf)
    try:
        include_pass4 = not args.no_pass4
        if args.ensemble > 1:
            report = run_ensemble_meta_review(
                client, args.model, skill_body, pdf_part, args.venue, include_pass4, args.ensemble
            )
        else:
            print(f"Auditing `{args.pdf.name}` with `{args.model}` (venue={args.venue}, pass4={include_pass4})...")
            report = run_single_audit(
                client, args.model, skill_body, pdf_part, args.venue, include_pass4
            )

        out_path = args.out or args.pdf.with_name(f"{args.pdf.stem}_audit.md")
        out_path.write_text(report + "\n", encoding="utf-8")
        print(f"Audit complete in {time.perf_counter() - t0:.1f}s -> saved to {out_path}")

        if args.revise:
            print(f"Running Mode B Grounded Revision on `{args.revise.name}`...")
            t1 = time.perf_counter()
            worklog, revised_tex = run_grounded_revision(
                client,
                args.model,
                skill_body,
                pdf_part,
                report,
                args.revise,
                args.exp_log,
                args.bib,
                args.venue,
            )
            wl_path = args.revise.with_name(f"{args.revise.stem}_worklog.json")
            rev_path = args.revise.with_name(f"{args.revise.stem}_revised.tex")
            wl_path.write_text(worklog + "\n", encoding="utf-8")
            rev_path.write_text(revised_tex + "\n", encoding="utf-8")
            print(
                f"Revision complete in {time.perf_counter() - t1:.1f}s ->\n"
                f"  Worklog:     {wl_path}\n"
                f"  Revised TeX: {rev_path}"
            )
    finally:
        cleanup_uploaded(client, [uploaded])


if __name__ == "__main__":
    main()
