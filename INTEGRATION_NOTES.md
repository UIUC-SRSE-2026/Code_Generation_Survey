# Integration branch notes

`integration` merges all 58 remote section branches into one tree on top of
`origin/main`.

**The target venue is now Information and Software Technology (Elsevier), not
TMLR, and the manuscript has been reformatted accordingly.** See
`SUBMISSION_READINESS.md` for what still blocks submission,
`AUTHOR_CONTRIBUTIONS.md` for the proposed author order, and
`BIBLIOGRAPHY_VERIFICATION.md` for the remaining duplicate references.

It builds: **177 pages in Elsevier review format, 0 LaTeX errors, 0 BibTeX
errors, 0 undefined citations.**

Contributors should **rebase onto `integration`** rather than merge from it. The
preamble changed with the format conversion, so a branch cut beforehand will
conflict there on every merge; rebasing avoids this.

Second round (this update) merged 4 new branches and 7 updated ones:
`biruk-abza/3.5`, `biruk-abza/9.2`, `kalkidan-mengistu/5.3`,
`kalkidan-mengistu/9.3`, `neevan-redkar/5.6`, `neevan-redkar/6.1`,
`rahul-bharti/5.2`, `rahul-bharti/9.1`, `rahul_bharti/3.3`, `rahul_bharti/5.1`,
`rahul_bharti/12.1`.

Build with `pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex`
from `Code_Generation_Survey/`.

## How conflicts were resolved

Every branch merges into `main` cleanly on its own; conflicts only arise between
branches. The rules used:

| File | Rule |
|---|---|
| `main.bib` | Union of entries, deduplicated by citation key. Where one key had two different bodies, the more complete one (more fields) was kept. |
| `main.tex` | Hunks containing only `\label`, `\assignment`, `\usepackage` or comments were unioned (a heading may carry several labels; dropping one breaks `\ref`). Hunks with real prose were resolved individually. |
| `main.pdf`, `main.bbl` | No longer tracked — see below. |
| A rewritten section | Where a branch had been merged before and its author has since rewritten that section, the incoming version wins — but only after checking every line of our side also existed at that branch's previous tip, so a rewrite never silently drops another author's work. |

## Decisions that need a human to confirm

1. **`Devansh-Upadhyay-Sections` trailing `%`.** That branch's tooling appended
   ` %` to 281 lines of `main.tex`. The markers exist on no other branch and not
   on `origin/main`, and they collided with every branch touching those lines.
   They were stripped. The branch's genuine prose (the rewritten contributions
   section) merged cleanly and is retained.

2. **Duplicated Motivation section.** `Tanishka-Randive/10.5` carried an older
   copy of the Motivation section already merged from `Tanishka-Randive/1.1`.
   The newer version was kept: it uses `\citep` rather than `\cite`, correct
   `1{,}109` spacing, and adds the caveat that the quoted figures come from
   different systems and are not comparable. No sentence was lost.

3. **`main.pdf` and `main.bbl` are no longer tracked.** Both are build output.
   Tracking the PDF made every branch collide on a binary nobody reviews, and two
   branches had already deleted it. `main.bbl` arrived tracked via
   `kalkidan-mengistu/9.3`; a stale committed copy can shadow the one bibtex
   generates. Working copies are left on disk and ignored via `.gitignore`.
   `main-accepted.pdf` is still tracked deliberately.

3a. **Four Section 9.3 references were recovered.** That branch cited
   `HuangETAL2026TyFlow`, `MundlerETAL2025TypeConstrained`, `MundlerETAL2026CFG`
   and `TaETAL2026SearchDiff` but added them only to the generated `main.bbl`,
   never to `main.bib` — so they resolved only against the stale artifact. They
   have been transcribed into `main.bib` verbatim from that `.bbl`. **Please
   verify the venues before submission.** `MundlerETAL2026CFG` duplicates a paper
   already present under four other keys.

4. **BibTeX key case collisions.** Five papers were entered under keys differing
   only in case (e.g. `Gong2025DiffuCoder` / `gong2025diffucoder`). BibTeX matches
   keys case-insensitively, so after merging it reported `Repeated entry` and
   dropped one of each pair — and because a case mismatch inside a multi-key
   `\citation{}` aborts the rest of that list, unrelated keys such as
   `zhang2025ddot` silently went undefined too. The lower-case entry of each pair
   was kept (more cited, titles brace-protected) and 9 citations rewritten.

## Outstanding, pre-existing (not caused by the merge)

### 7 citations with no matching bib entry

(Was 11 last round; collaborators have since defined four of them.)

None of these keys is defined on *any* branch — they were never added. Suggested
targets are by string similarity; please confirm before applying.

| Cited key | Likely intended entry |
|---|---|
| `DBLP:journals/corr/abs-2506-20639` | arXiv 2506.20639 is DiffuCoder → `gong2025diffucoder` |
| `Parasuraman1997` | `ParasuramanRileyETAL1997Automation` |
| `Parasuraman2010` | `ParasuramanManzeyETAL2010Complacency` |
| `Perry2023InsecureCode`, `perry2023insecure` | `PerryETAL2023InsecureCode` |
| `Skitka1999` | `SkitkaETAL1999AutomationBias` |
| `peng2025cweval` | `PengETAL2025CWEval` |

### 68 papers entered under more than one key

Different branches invented different key conventions for the same paper, so the
rendered bibliography contains roughly 90 duplicate references. This is an
editorial cleanup (it means rewriting hundreds of citations) and was deliberately
left alone. The worst cases:

- 5 keys — CDC: `Shao2026CDC`, `ShaoETAL2026CDC`, `ShaoETAL26CDC`, `cdc2026`, `shao2026constrained`
- 5 keys — CFG decoding: `MuendlerETAL2025ConstrainedDLLM`, `MundlerETAL2025CFGDiffusion`, `MundlerETAL25CFGCD`, `cfgcd2025`, `mundler2025constraineddiffusion`
- 5 keys — static-analysis rewards: `OuyangETAL2026StaticAnalysisRewards`, `OuyangETAL2026StaticRewards`, `OuyangETAL26BeyondExecution`, `ouyang2026beyondexecution`, `ouyang2026static`
- 4 keys each — Block Diffusion, LLaDA, ReFusion, DreamOn, RepoCoder, length regularization

Agreeing one convention (the `AuthorETALYearShortname` form is the most common)
and rewriting once would remove all of them.
