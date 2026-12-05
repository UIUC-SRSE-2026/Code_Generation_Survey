# Internal review and resolutions

Five internal review passes were run against the manuscript from distinct
perspectives: domain expert, systematic-review methodologist, statistician,
scientific editor, and a sceptical referee asked whether the paper should be
desk-rejected. They are quality control, not peer review, and they do not
substitute for it.

They found more than the drafting defects they were looking for. The summary
below separates what has been fixed from what has not, because the second list
is what determines whether this manuscript can be submitted.

## The most serious finding: unsourced quantitative claims

Two bibliography entries carried `author={Anonymous}`, no identifier and no
venue, and titles that resolve to nothing in Crossref:

- `flexmdm2024`, "FlexMDM: Flexible Masked Diffusion Models for Code Generation with Dynamic Token Selection"
- `s2d2code2024`, "Speculative and Score-Driven Diffusion for Code Synthesis"

They were cited five times, in every case as the sole source for a specific
number, and one of them was load-bearing in Appendix D, where it supplied the
only diffusion result above function scope. Sections 5.5 and 8.3 were
near-duplicate texts carrying the same six figures under two different sets of
keys. The "real" keys in the Section 5.5 version did not support the claims
either: the figures were attributed to MDLM, which reports no code experiments
at all, and to FlexMDM, which is a variable-length method rather than a
confidence-schedule one.

**Resolved.** Both entries deleted, all five citations removed, the Section 8.3
passages deleted, Section 5.5 rewritten with no figure that cannot be sourced,
and the Appendix D row and the finding built on it withdrawn. A check for other
placeholder entries found none.

The likely mechanism matters for what the authors should do next. Fifty-eight
section branches were merged mechanically, a declared generative-AI drafting
step was used, and `author={Anonymous}` is what an unresolved placeholder looks
like. **Every author should re-verify the numbers in the sections they wrote.**
An automated check cannot find a number that is wrong but plausibly sourced.

## Also resolved

| Finding | Resolution |
|---|---|
| CDC, cited 37 times, is authored by this article's corresponding author; no disclosure anywhere | Disclosed in Section 2.4 and in the competing-interest declaration |
| 31 papers held two to seven bibliography keys each; CFG-CD had seven, with three mutually exclusive venues asserted at once | Merged to one key per work; 61 keys retired, 296 entries remain |
| Section 12.7 asserted Mercury's throughput was measured "on multi-H100 clusters"; three other sections state the device count is unreported | Removed |
| Section 11.4 claimed grammar-constrained decoding "consistently preserv[es] or improv[es] functional correctness"; Section 9.5's own re-analysis shows otherwise | Section 11.4 now carries the qualification |
| Section 6.2 listed DiffuCoder as trained from scratch; Section 4.4 presented that internal error as a disagreement between sources | Corrected in both |
| Section 1.3 presented LLaDA's 8B comparison as the field's methodological standard; LLaDA states it trained no matched 8B baseline | Scoped to the 1.5B scale, where the control holds |
| Section 9.3 asserted that no paper conditions denoising on a static pass; CDC's MDFI does, as four other sections describe | Three absence claims qualified |
| Section 9.3 reported CDC's 34.26 as a delta, credited it to the wrong component, and denied static analysis was involved | Corrected to an absolute level, a 22.2 pp gain, by MDFI |
| Section 9.6 attributed CDC's comparison to the CWEval benchmark paper | Re-attributed |
| The comparability protocol had three cardinalities: ten, seven and five | All three now name the same seven |
| Abstract claimed "every" comparison was classified, which Appendix E disclaims, and presented revisable intermediate states as inherent, which Section 11.3 refutes | Both corrected; the Method paragraph now declares the review's deviations |
| Appendix F claimed the repository holds "exactly one computational artifact" and "no plotting scripts" | Corrected against the actual tree |
| Appendix A cited a coverage script that did not exist | Script committed, path fixed |
| No quality-assessment stage, and no pre-specified synthesis method, neither declared | Both declared in Section 2.5 |
| Section 2.3 described the criteria as "predefined" | Replaced with what the record supports |
| Six drafting briefs and two outline questions still rendered as body text | Removed |
| Section 10.6: inventory omitted the survey's own most-controlled reversal; dispersion undercounted tenfold; sampling bound described backwards; sign-change argument stronger than the data; pooled inference inside a section disavowing pooling; figure drew a null band as if it were a confidence interval | Rebuilt; see the commit for the full list |

## Not resolved, and why

**The 152 papers are not enumerated anywhere.** No list, no screening
spreadsheet. The bibliography cannot substitute. This disables audit of every
headline count in Section 2.5. The authors state they hold the records; this is
the highest-value remaining fix and nobody outside the team can do it.

**No search window or cutoff date.** Sections 1.2 and 1.3 each defer to the
other; Section 2.2 gives no dates. An unanswered author comment at line 257
asks the same question. Only the authors know the answer.

**157 of 357 bibliography entries were never checked** against any source, and
author names throughout are unverified because the automated check compared
against the wrong half of each name. 32 entries disagree with their source on
year, eight on title, and twelve are typed as conference papers that the source
shows only as preprints.

**Is "systematic literature review" the right label?** The methodology reviewer
argued no, and the argument is strong: no protocol, no multi-index search, no
duplicate screening, no quality assessment, and 72 of 152 papers arrived by
snowballing. Two body subsections already concede they are "not an exhaustive
systematic review". The suggested alternative is a multivocal literature review
(Garousi et al.), which fits a corpus that is 93/152 grey literature and would
supply the missing quality instrument. **This is a decision for the authors**,
not one to make on their behalf, because it changes what the paper claims to be.

**Length and fit.** 214 pages and roughly 76,000 words, against an evidence
core of perhaps 25,000. Zero of 357 references cite IST, EMSE, MSR, ICSME or
SANER. Two reviewers independently recommended splitting: the evaluation and
evidence material here, the modelling survey elsewhere. One documented roughly
9,500 words of removable redundancy with specific locations.

**Cross-section incoherence that remains.** Four sections nominate different
"strongest comparison in the survey"; two draw opposite conclusions from the
same DreamOn result; ME-DLM's 11.6 points is attributed to four different
baselines; AnCoder's one number supports three incompatible conclusions;
DiffuCoder's EvalPlus gain appears five ways, one arithmetically wrong.

**Editorial.** Mixed British and American spelling throughout, split by author.
Eight floats never referenced. `macros.tex` barely used. Section 5.6 and
Section 7.1 need rewriting for grammar. Sections 9.7 and 11.4 are off-register.
Em dashes stripped to double spaces in two subsections.

## The reviewers' recommendations

Domain expert: major revision, conditional on removing the fabricated
references (now done) and resolving the attribution errors (now done).
Methodologist: major revision; relabel the study.
Statistician: recompute Section 10.6 before it can be read as the main
contribution (now done).
Editor: major revision; one editor with authority over the whole file; cut
10,000 words.
Sceptical referee: reject, specifically because of the unsourced citations,
with the observation that the paper hiding inside the manuscript is worth
publishing. That objection has been addressed since the review was written, but
the lesson it draws stands: this manuscript's thesis is that the literature's
evidentiary hygiene is poor, so its own must be beyond question.
