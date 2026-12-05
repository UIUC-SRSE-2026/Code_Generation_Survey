# Submission readiness: Information and Software Technology

Target: *Information and Software Technology* (Elsevier, INFSOF), via Editorial
Manager. This file tracks what stands between the current `integration` branch
and a submittable manuscript.

Current state: 73,850 words, 95 headings, 177 pages in Elsevier review format.
Builds with no LaTeX errors, no BibTeX errors, and no undefined citations or
references.

```
cd Code_Generation_Survey
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

## Blocking: the article cannot be submitted until these are done

### 1. Fifteen stub sections, all owned by six people

Every remaining stub belongs to a lead who has contributed no text to the
manuscript so far. This is the critical path, and it is narrow.

| Owner | Outstanding sections |
|---|---|
| Sumaiya Sinha | §1.4 Organization, §2.2 Search Strategy, §4.2 Historical Development, App. A Search Protocol |
| Daksh Kumar | §4.4 Master Table, App. B Extraction Schema, App. C Extended Tables |
| Yi Wei | §10.1 Evaluation Tasks, §10.6 Quantitative Meta-Analysis |
| Muhammad Hassan | §11.2 Where Evidence Is Inconclusive, App. E Claim Ledger |
| Asif Zubayer Palak | §3.1 Autoregressive Code Generation, §6.3 Code Data and Tokenization |
| Moaz Akram Khan | App. F Reproducibility Checklist |
| Anika Islam | App. D Benchmark Catalogue |

These are not peripheral. INFSOF assesses a secondary study largely on its
review apparatus, and the outstanding items *are* that apparatus: the search
protocol, the extraction schema, the claim ledger, the reproducibility checklist
and the quantitative meta-analysis. A reader cannot currently tell how the
literature was selected or how its claims were checked.

Two are load-bearing beyond their length:

- **§10.6 Quantitative Meta-Analysis** is a one-line `\todo`. Section 10.7
  promises readers that every result is classified as directly, partially or
  non-comparable, §1.3 lists comparability criteria as a contribution, and the
  structured abstract now states that a substantial fraction of published
  comparisons cannot isolate the decoding paradigm. Nothing in the manuscript
  demonstrates that yet. This is the single highest-value missing piece.
  `reproducibility/section_9_5/` is the model to follow: it is the only place in
  the repository where a published result is re-derived rather than restated.
- **App. E Claim Ledger** is what makes §2.4 auditable. §2.4 states that core
  papers were independently reviewed by a second reviewer and that every
  extracted claim carries an evidence-confidence label. If that process was not
  actually run, §2.4 is itself an unsupported methods claim, and referees do
  check this.

### 2. The number of primary studies is unknown

The structured abstract and the methodology section both need the count of
studies screened and included. It is currently the placeholder `\nstudies`,
which renders as a red **[N]** so it cannot reach a referee unnoticed. It comes
from §2.2 and Appendix A and must not be guessed.

### 3. Affiliations are missing

The author list is populated and ordered, but every author points at a single
placeholder affiliation. Only three could even be guessed, from commit email
domains, and none is verified: `iitrpr.ac.in`, `iiitd.ac.in`, `virginia.edu`.
Everyone else committed from a personal address. One `\affiliation` per
institution is needed before submission.

### 4. Coordination markers are still switched on

`\showassignmentstrue` prints a purple *Lead / Support* line under every
section. Set `\showassignmentsfalse` before generating the submission PDF. Also
check whether INFSOF is reviewing this double-blind; if so, add the `doubleblind`
class option and remove the author block.

### 5. Sixty-seven duplicate references remain

Thirty-five papers are still entered under more than one key, which prints 67
redundant references. These were not merged automatically because the duplicate
entries disagree on year or venue, so choosing one asserts where the work
appeared. See `BIBLIOGRAPHY_VERIFICATION.md` for the per-paper worklist; the
team needs to agree a convention (published version preferred, arXiv as
fallback) and then verify each group against the source.

## Done

- **Format converted to Elsevier.** `elsarticle` with
  `[review,3p,times,numbers]`, a proper `frontmatter` block, `\journal`,
  `\corref` and `\keyword`. The body needed no changes. `elsarticle.cls` and the
  three Elsevier `.bst` files are vendored, because the class is not installed
  here and Editorial Manager requires them uploaded with the manuscript.
- **Structured abstract.** INFSOF does not handle manuscripts without one. The
  abstract is now written under the five required headings: Context, Objective,
  Method, Results, Conclusion.
- **Numbered citations**, via `elsarticle-num`, matching INFSOF's style.
- **`macros.tex`.** One definition per recurring term. `pass@1` had been typeset
  seven different ways and appeared in two different capitalisations 46 and 8
  times; "percentage points" was written as `pp` 14 times; 16 citations used
  `\cite` among 749 `\citep`. All normalised.
- **Zero undefined citations**, down from 18 over the course of integration. The
  last six were keys that pointed at nothing (`Parasuraman1997`, `Skitka1999`
  and four others) and now point at the entries they meant.
- **49 duplicate references removed**, where the duplicates agreed on title,
  year and arXiv identifier.
- **All 58 section branches merged**, including the four new ones and the
  taxonomy figure for §4.3, whose `\includegraphics` path was broken and only
  resolved when compiling from the repository root.
- **Author order proposed** from measured contribution. See
  `AUTHOR_CONTRIBUTIONS.md`.

## Known friction from the format change

The preamble now differs from every section branch, so each future merge from a
branch cut before this change will conflict on the preamble. The resolution is
always to keep the `integration` version. Ask contributors to rebase onto
`integration` rather than merge from it, and the conflicts disappear.

Editorial Manager cannot process submissions containing subfolders. `figures/`
must be flattened at submission time; `\graphicspath{{./}{figures/}}` is already
set so flattening will not break anything.

## What I could not verify

The INFSOF Guide for Authors sits behind a ScienceDirect endpoint that refuses
automated requests (HTTP 403). The structured-abstract requirement and its five
headings, and the numeric citation style, come from an indexed copy of that page
rather than the page itself. **Someone should open the Guide for Authors in a
browser and confirm**: the abstract word limit, whether Highlights are required,
which declarations are mandatory (CRediT, competing interest, data availability),
any length limit for review articles, and whether a specific review protocol
(Kitchenham, PRISMA) must be cited. §2.4 already cites Kitchenham and PRISMA,
which is the right instinct.
