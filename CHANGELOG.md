# Change log

Changes made to bring the manuscript from the state of the merged section
branches to a submittable draft for *Information and Software Technology*.
Grouped by kind rather than by commit; `git log origin/main..integration` has
the commit-level record.

## Research integrity

- **Section 2.4 contradicted Section 2.5 and has been corrected.** Section 2.4
  claimed that core papers were independently reviewed by a second reviewer and
  that disagreements between reviewers were resolved by returning to the source.
  Section 2.5, written from the measured record, states that extraction was
  single-reviewer and that no inter-rater agreement statistic exists. Section
  2.5 is the accurate account. Section 2.4 now states single-reviewer
  extraction, names the control that was applied (verification against the
  primary document) and the one that was not (independent duplicate
  extraction), and points to the claim ledger so individual claims can be
  checked. No reviewer participation, agreement statistic or screening decision
  has been invented anywhere.
- **Section 2.4 no longer implies uniform application of the extraction
  schema**, which Section 2.5 contradicts for the efficiency and disclosure
  fields.
- **The study count is sourced, not guessed.** Section 2.5 records 80 + 51 + 21
  = 152 papers read in full. `\nstudies` is now 152 and the abstract says
  "papers read in full" rather than "primary studies", which is what the number
  counts.
- **No PRISMA flow diagram is presented.** Title-and-abstract screening counts
  were not retained, so Appendix A reports the stages that are recoverable and
  states plainly which are not, rather than reconstructing them.
- **Appendix E states its own provenance.** The claim ledger was compiled from
  the manuscript's own evidence markings by a single reviewer after those
  sections were written. It is labelled as a derived index, not as a record of
  independent adjudication.

## New content

Fifteen outstanding sections and appendices were written: 1.4, 3.1, 3.2, 3.5,
4.2, 4.4, 6.2, 6.3, 8.1.2, 8.1.3, 10.1, 10.6, 11.2, 12.5, the Conclusion, and
Appendices A, B, C, D, E and F. No `\todo` markers remain.

**Section 10.6** is the substantive addition: a structured quantitative
synthesis of 46 reported comparisons, each with provenance to the table or line
that supplies it. It deliberately reports no pooled effect size, because the
studies are not exchangeable. Its findings: of 13 cross-paradigm comparisons, 5
are not directly comparable; across the 8 that are, the difference in pass@1
has median &minus;1.0 and mean +0.4 percentage points against a range of 17.3;
2 of the 4 studies contributing more than one cross-paradigm comparison reverse
the sign of the effect within the study; and 10 of the 17 margins measurable
against a stated benchmark size fall inside that benchmark's conservative
sampling bound. Dataset, script and figure are in
`reproducibility/section_10_6/`.

## Format

Converted to Elsevier `elsarticle` with `[review,3p,times,numbers]`, a proper
`frontmatter` block and `elsarticle-num` citations. The structured abstract now
carries the five headings INFSOF requires. The class and three `.bst` files are
vendored because the class is not in the TeX distribution Editorial Manager
uses. Elsevier declarations added: CRediT, competing interest, funding,
generative-AI disclosure, data availability; each marked as requiring human
confirmation.

Three figures used explicit `figures/` paths, which break when the tree is
flattened for Editorial Manager. The prefix was removed so resolution goes
through `\graphicspath`, which works in both layouts. Both are verified to
build.

## Bibliography

406 entries reduced to 357 by consolidating duplicates that agreed on title,
year and identifier. Undefined citations reduced from 18 to 0; BibTeX errors
from 36 to 0. 200 of 357 entries have since been checked against Crossref,
DataCite, arXiv or OpenAlex, finding 32 year disagreements, 8 title
disagreements and 12 entries typed as conference papers that the source shows
only as preprints. 157 entries remain unchecked and are listed as such. The
automated author-name check was invalid and is excluded; author names are
unverified.

## Terminology

`macros.tex` added. `pass@1` had been typeset seven different ways in two
capitalisations; "percentage points" was written as "pp" 14 times; 16 citations
used `\cite` among 749 `\citep`. All normalised.

## Coverage

A coverage audit was run against OpenAlex on 2026-12-05 and is partial: two and
a half of seven query families completed before the unauthenticated shared-
address daily budget was exhausted. It nonetheless identified two in-scope
papers absent from the corpus, both confirmed to exist by resolving their
identifiers against arXiv. Neither has been cited, because neither has been
read in full; both are recorded in Appendix A as a dated gap.

## Authorship

Author order proposed from measured contribution to the current manuscript
(`AUTHOR_CONTRIBUTIONS.md`). Six section leads who have contributed no text are
commented out of the author block pending a team decision. Eighteen further
people are named in `\assignment` lines or an integrator note but are not
authors and have no commits; the file records that the git-based measurement
cannot see screening and extraction work and that the question must be settled
by asking them.

## Known to be unverified

The official Guide for Authors could not be retrieved (ScienceDirect returns
HTTP 403 to automated requests). The formatting requirements applied here come
from an indexed copy of that page and should be confirmed in a browser.
