# Integration branch notes

`integration` merges all 54 remote section branches into one tree on top of
`origin/main` (203 commits). It builds: **122 pages, 0 LaTeX errors, 0 BibTeX
errors.** Nothing has been pushed.

Build with `pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex`
from `Code_Generation_Survey/`.

## How conflicts were resolved

Every branch merges into `main` cleanly on its own; conflicts only arise between
branches. The rules used:

| File | Rule |
|---|---|
| `main.bib` | Union of entries, deduplicated by citation key. Where one key had two different bodies, the more complete one (more fields) was kept. |
| `main.tex` | Hunks containing only `\label`, `\assignment`, `\usepackage` or comments were unioned (a heading may carry several labels; dropping one breaks `\ref`). Hunks with real prose were resolved individually. |
| `main.pdf` | No longer tracked — see below. |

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

3. **`main.pdf` is no longer tracked.** It is build output; tracking it made
   every branch collide on a binary nobody reviews, and two branches had already
   deleted it. The working copy is left on disk and ignored via `.gitignore`.
   `main-accepted.pdf` is still tracked deliberately.

4. **BibTeX key case collisions.** Five papers were entered under keys differing
   only in case (e.g. `Gong2025DiffuCoder` / `gong2025diffucoder`). BibTeX matches
   keys case-insensitively, so after merging it reported `Repeated entry` and
   dropped one of each pair — and because a case mismatch inside a multi-key
   `\citation{}` aborts the rest of that list, unrelated keys such as
   `zhang2025ddot` silently went undefined too. The lower-case entry of each pair
   was kept (more cited, titles brace-protected) and 9 citations rewritten.

## Outstanding, pre-existing (not caused by the merge)

### 11 citations with no matching bib entry

None of these keys is defined on *any* branch — they were never added. Suggested
targets are by string similarity; please confirm before applying.

| Cited key | Likely intended entry |
|---|---|
| `DBLP:journals/corr/abs-2506-20639` | arXiv 2506.20639 is DiffuCoder → `gong2025diffucoder` |
| `labs2025mercuryultrafastlanguagemodels` | Mercury → `khanna2025mercury` |
| `Parasuraman1997` | `ParasuramanRileyETAL1997Automation` |
| `Parasuraman2010` | `ParasuramanManzeyETAL2010Complacency` |
| `Perry2023InsecureCode`, `perry2023insecure` | `PerryETAL2023InsecureCode` |
| `Skitka1999` | `SkitkaETAL1999AutomationBias` |
| `Xue2026AnCoderAC` | `xue2026ancoder` |
| `nie2025large` | `nie2026large` or `nie2025llada` |
| `peng2025cweval` | `PengETAL2025CWEval` |
| `zheng2024a` | unclear — `zheng2026crates`? |

### 67 papers entered under more than one key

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
