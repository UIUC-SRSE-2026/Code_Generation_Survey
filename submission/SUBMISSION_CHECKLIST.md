# Editorial Manager submission checklist — Information and Software Technology

Status key: **DONE** verified in this repository · **HUMAN** needs a person ·
**VERIFY** stated requirement I could not confirm against the official page.

## Blocking on a human (cannot be completed by anyone but the authors)

| # | Item | Status | Note |
|---|---|---|---|
| 1 | Author affiliations | **HUMAN** | Every author currently points at one placeholder, `AFFILIATION TO BE SUPPLIED`. Only three could even be guessed from commit-email domains and none is verified. One `\affiliation` per institution is required. |
| 2 | Corresponding author email and postal address | **HUMAN** | `\cortext` is present; the address is not. |
| 3 | CRediT roles | **HUMAN** | Drafted in the manuscript from measured contributions; CRediT requires each author to agree their own roles. |
| 4 | Competing-interest declaration | **HUMAN** | Drafted as "none"; each author must confirm or declare. Anyone affiliated with or funded by a developer of a surveyed system must declare it. |
| 5 | Funding statement | **HUMAN** | Drafted as "no specific grant"; must be confirmed, with funder and grant numbers where they apply. |
| 6 | Generative-AI disclosure | **HUMAN** | Elsevier requires disclosure where generative AI was used in the writing process. A statement is drafted describing the use in this working copy, but it cannot speak for what each contributor did. The authors must verify and complete it. **Do not submit without resolving this.** |
| 7 | Data-availability statement | **HUMAN** | Drafted; needs the repository URL or an archive DOI. |
| 8 | All authors approve submission | **HUMAN** | Including the six leads whose sections were written by others — see note below. |
| 9 | Author list and order | **HUMAN** | Derived from measured contribution in `AUTHOR_CONTRIBUTIONS.md`. Six leads are commented out in `main.tex` because they contributed no text; this is a decision the team must take explicitly, not inherit. |
| 10 | Suggested reviewers | **HUMAN** | Editorial Manager asks for these. |

## Blocking on work that is identified but not finished

| # | Item | Status | Note |
|---|---|---|---|
| 11 | 157 bibliography entries unverified | open | Verification stopped at 200 of 357 when the metadata APIs rate-limited. Re-run `bib_report.py`'s collector. Listed in `BIBLIOGRAPHY_VERIFICATION.md` §6. |
| 12 | 32 entries disagree with their source on year | open | Mostly preprints that have since appeared at a venue. Substitute the published version. |
| 13 | 8 entries disagree with their source on title | open | Either the identifier is wrong or the work was retitled; each must be opened. |
| 14 | 12 entries typed `@inproceedings` show no published venue | open | Supply proceedings details or retype to `@misc`. |
| 15 | Author names unverified throughout | open | The automated check was invalid (see `BIBLIOGRAPHY_VERIFICATION.md` §3) and must be re-run. |
| 16 | Coverage audit incomplete | open | Two and a half of seven query families ran before the OpenAlex shared-address budget was exhausted; it found two in-scope papers already missing from the corpus. Completing it needs an API key. |
| 17 | Two known-missing in-scope papers | open | arXiv:2609.38257 and arXiv:2610.10786. Both must be read in full and extracted under the Appendix B schema before being cited. |
| 18 | `\showassignmentstrue` still on | open | Prints a purple Lead/Support line under every section. Set `\showassignmentsfalse` before generating the submission PDF. |
| 19 | Red placeholder markers in the declarations | open | Deliberate, so they cannot reach a referee unnoticed. Remove once items 3-7 are resolved. |
| 20 | Length | open | 219 pages and roughly 76,000 words. Long for the journal; see the editorial review for specific cuts. |

## Raised by the internal review, still open

See `INTERNAL_REVIEW.md` for the full record. These are the items that survived
the fix pass and that nobody outside the author team can close.

| # | Item | Note |
|---|---|---|
| 21 | **Re-verify every number against its source, per author** | Two fabricated references supporting five quantitative claims were found and removed, together with figures misattributed to papers that do not contain them. An automated check cannot find a number that is wrong but plausibly sourced. Each author should re-check the sections they wrote. This is the single most important item in this file. |
| 22 | The 152 papers are not enumerated anywhere | No list, no screening spreadsheet. Every count in Section 2.5 is therefore unauditable. The team holds the records; publishing the extraction table closes it. |
| 23 | No search window or publication cutoff | Sections 1.2 and 1.3 defer to each other and Section 2.2 gives no dates. Only the authors know them. |
| 24 | Decide whether this is a systematic literature review | The methodology review argues the label is not supportable (no protocol, no multi-index search, no duplicate screening, no quality assessment, 72 of 152 papers snowballed) and recommends repositioning as a multivocal literature review. This changes what the paper claims to be, so it is the authors' call. |
| 25 | Length and venue fit | 214 pages, ~76,000 words, against an evidence core of perhaps 25,000. No reference cites IST, EMSE, MSR, ICSME or SANER. Two reviewers independently recommended splitting. |
| 26 | Cross-section incoherence | Four sections nominate different "strongest comparison"; ME-DLM's 11.6 points is attributed to four baselines; AnCoder's one number supports three conclusions; DiffuCoder's EvalPlus gain appears five ways, one arithmetically wrong. |
| 27 | Copy-editing pass | Mixed British and American spelling split by author; eight floats never referenced; Sections 5.6 and 7.1 need rewriting for grammar; Sections 9.7 and 11.4 are off-register; em dashes stripped in two subsections. |

## Done and verified

| Item | Status | Evidence |
|---|---|---|
| Elsevier `elsarticle` class, `[review,3p,times,numbers]` | **DONE** | Builds clean. |
| Structured abstract with the five required headings | **DONE** | Context / Objective / Method / Results / Conclusion. IST does not handle manuscripts without one. |
| Numbered citation style | **DONE** | `elsarticle-num`. |
| Keywords | **DONE** | `\keyword` block present. |
| Compiles from a clean environment | **DONE** | `pdflatex`, `bibtex`, `pdflatex` ×2: 214 pages, 0 LaTeX errors, 0 BibTeX errors, 0 undefined citations, 0 undefined references. |
| No `\todo` markers | **DONE** | Zero remaining. |
| No unwritten sections | **DONE** | All fifteen stubs written. |
| Every table and figure referenced in text | **DONE** | Checked at build. |
| Class and `.bst` files vendored for upload | **DONE** | `elsarticle.cls` and three `.bst` files are in the manuscript directory; the class is not in the TeX distribution Editorial Manager uses. |
| Highlights | **DONE** | `submission/highlights.txt`, all five within the 85-character limit. |
| Cover letter | **DONE** | `submission/cover_letter.md`, with bracketed fields for the authors. |
| Reproducibility artifacts | **DONE** | `reproducibility/section_9_5/` and `section_10_6/`, both with README, script, data and results. |

## Packaging

Editorial Manager cannot process submissions containing subfolders. Run
`submission/package_for_em.sh` to produce a flat directory. `\graphicspath`
already includes `./`, so flattening does not break image resolution.

## Could not verify

**VERIFY** The official Guide for Authors sits behind a ScienceDirect endpoint
that refuses automated requests (HTTP 403 on every attempt). The structured
abstract and its five headings, the numeric citation style, and the
no-subfolders rule all come from an indexed copy of that page rather than the
page itself. Before submitting, open the Guide for Authors in a browser and
confirm: the abstract word limit, whether Highlights are mandatory or optional,
which declarations are required and in what order, any length limit for review
articles, whether review is single- or double-blind (if double-blind, add the
`doubleblind` class option and remove the author block), and whether a specific
review protocol must be cited. Sections 2.3 and 2.4 already cite Kitchenham and
PRISMA.
