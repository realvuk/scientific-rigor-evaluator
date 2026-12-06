# Scientific Rigor Evaluator v2.0 (Award-Standard AI Skill)

An empirically grounded, multi-pass AI agent skill that audits—and optionally revises or compares—academic AI/ML/NLP manuscripts (`ACL`, `EMNLP`, `NeurIPS`, `ICLR`) against statistical separators between **Best Papers**, **Standard Accepted**, and **Rejected** submissions, enhanced with multi-agent evaluation and revision workflows from **PaperOrchestra** (Song et al., 2026).

## Empirical Basis & Blind Validation
- **Training Corpus:** `N = 525` unique main-track papers (`395` Best Papers from ACL/EMNLP/NeurIPS, `100` Standard Accepted from ACL/NeurIPS, `30` Rejected from ICLR) — see `evidence/analysis_report.md`.
- **Top Empirical Separators:**
  - **Universal invariants:** Deeper Analysis & Discussion page budget (`17.8%` vs. `12.9%` rejected, *p* < 0.0001, Cliff's *d* = +0.45), leaner Method/Theory (`26.6%` vs. `30.8%`, *p* = 0.002), faster speed to core problem statement (median `3` vs. `4` sentences, *p* = 0.006), explicit error analysis (`75.2%` vs. `46.7%`, *p* = 0.001), statistical significance testing (`26.6%` vs. `3.3%`, *p* = 0.009), bold run-in lead-ins (`97.2%` vs. `86.7%`, *p* = 0.016), and specific methodological limitations (`99.5%`).
  - **Venue Toggles (`[VENUE: ACL/EMNLP]` vs. `[VENUE: NeurIPS]`):** Prevents penalizing NeurIPS papers for NLP norms (`ACL/EMNLP` Best averages `4.06` tables & `41%` bulleted contributions; `NeurIPS` Best averages `1.89` tables, `63.6%` inline-prose contributions, and `27.3%` main-empirical-finding Figure 1 plots).
- **Blind Held-Out Validation (`n = 40` unseen papers: 20 Best Papers vs. 20 Rejected):**
  - **Overall ROC-AUC:** **0.9075** (Pass 1: `0.8838`, Pass 2: `0.9038`, Pass 3 Claim-Evidence Audit: `0.9150`)
  - **Separation:** `best_paper` **68.8 ± 12.4** vs. `rejected` **46.9 ± 10.4** (*p* = 1.08e-05, Cohen's *d* = +1.92), **0/20 false positives** (`100%` precision) — see `evidence/validation_report.md`.
- **v2.0 Enhancements (from PaperOrchestra):**
  - Thematic Literature Review synthesis checks (`Cluster → Limitation → Bridge`), exhaustive dependency citations, and strict No-Unevaluated-SOTA rules.
  - Anti-inflation hard caps (`Pass < 5.0` caps Composite at `≤70`; `>85` requires `≥8.0` on all 3 passes; `"Not evidenced in the text"` rule).
  - **Pass 4 Visual-Text Fidelity & LaTeX Layout Gate** (catches figure-text contradictions, float placement issues, overflows, orphaned subsections, and safe page-limit trimming).
  - **4 Operating Modes:** Full Audit (Mode A), Grounded Rebuttal-via-Revision LaTeX Editing (Mode B), Blind Side-by-Side v1-vs-v2 Comparison (Mode C), and Multi-Reviewer Ensemble + Area Chair Meta-Review (Mode D).

---

## 3 Ways to Use This Skill

### Option 1: Install in an AI Coding Agent (Antigravity, Claude Code, Codex, Cursor)
Copy `scientific-rigor-evaluator/` into your skills directory:
- **Antigravity / universal agents:** `~/.agents/skills/scientific-rigor-evaluator/`
- **Claude Code:** `~/.claude/skills/scientific-rigor-evaluator/` (or `<project>/.claude/skills/scientific-rigor-evaluator/`)

Then prompt your agent:
- **Audit:** *"Audit `draft.pdf` using `scientific-rigor-evaluator` with `[VENUE: ACL/EMNLP]`."*
- **Compare revisions:** *"Run Mode C blind SxS comparison on `draft_v1.pdf` vs `draft_v2.pdf`."*
- **Grounded LaTeX revision:** *"Run Mode B grounded revision on `paper.tex` using `experimental_log.md` and `references.bib`."*

### Option 2: Upload Directly to Gemini / Claude / ChatGPT
Attach `SKILL.md` alongside your manuscript PDF (or two PDFs for Mode C SxS) and ask it to run `[VENUE: ACL/EMNLP]` or `[VENUE: NeurIPS]`.

### Option 3: Run via the Standalone CLI (`audit_paper.py`)
```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-api-key"

# Mode A: Standard 4-pass audit (use --model gemini-4-neon for sharpest Pass 3 critique)
python audit_paper.py draft.pdf --venue ACL/EMNLP --model gemini-4-neon

# Mode D: 3-Reviewer Ensemble + Area Chair Meta-Review
python audit_paper.py draft.pdf --venue NeurIPS --ensemble 3

# Mode C: Blind Side-by-Side verification (Draft v1 vs. Draft v2)
python audit_paper.py --sxs draft_v1.pdf draft_v2.pdf --venue ACL/EMNLP

# Mode B: Audit + Grounded Rebuttal-via-Revision LaTeX editing (zero hallucinated numbers/cites)
python audit_paper.py draft.pdf --venue ACL/EMNLP --revise paper.tex --exp-log experimental_log.md --bib references.bib
```

## Included Files
- `SKILL.md` — Complete v2.0 agent skill with YAML frontmatter (Passes 1–4 + Modes A–D).
- `audit_paper.py` — Standalone Gemini CLI supporting single audit, `--ensemble`, `--sxs`, and `--revise`.
- `requirements.txt` — Python dependency (`google-genai`).
- `evidence/analysis_report.md` — Full `N = 525` quantitative delta analysis.
- `evidence/validation_report.md` — Blind held-out validation results (`n = 40`).
