# Cover letter

**[Complete the bracketed fields before submission.]**

To the Editors, *Information and Software Technology*

Dear Editors,

We submit for your consideration **"[MANUSCRIPT TITLE AS ON THE TITLE PAGE]"**,
a systematic review of discrete diffusion models for code generation.

**What the paper does.** Discrete diffusion language models generate token
sequences by iterative denoising rather than strictly left to right, and a
growing literature claims this suits source code: bidirectional conditioning,
revisable intermediate states, parallel updates. We reviewed 152 papers in full
and extracted each against a common schema covering model design, training
configuration, evaluation, efficiency and reproducibility. The paper
contributes a code-specific taxonomy of the design space along eight axes, and
an assessment of which reported advantages over autoregressive generation are
actually supported by comparable evidence.

**Why it suits IST.** The paper's central contribution is about measurement
practice in an empirical software engineering literature rather than about
modelling. We assemble every quantitative diffusion-autoregressive comparison
the surveyed literature reports, classify each as directly, partially or
non-comparable against explicit criteria, and find that the evidence does not
support a paradigm-level conclusion: across the eight directly comparable
comparisons the median difference in pass@1 is -1.0 percentage points against a
range of 17.3, two of the four studies contributing more than one comparison
reverse the sign of the effect within the study, and ten of the seventeen
margins measurable against a stated benchmark size fall inside that benchmark's
sampling bound. We therefore decline to report a pooled effect size, and
explain why pooling would be invalid here. The paper closes with a reporting
protocol intended to make the next round of comparisons interpretable. This is
an evaluation-methodology contribution to a software engineering problem, which
we believe is squarely within IST's scope.

**Declared limitations.** We have been deliberately explicit about this
review's own methodological limits, and we would rather state them here than
have them discovered. Extraction was single-reviewer, with no duplicate
extraction of a sampled subset and therefore no inter-rater agreement
statistic. Semantic Scholar and Google Scholar were unreachable from our
environment throughout, so forward citation tracing was manual and is
incomplete; we hold no record of subscription-database searches.
Title-and-abstract screening counts were not retained, so we report the PRISMA
stages that are recoverable and do not present a flow diagram with
reconstructed numbers. Roughly half the corpus arrived by snowballing rather
than by protocol-driven search. Section 2.5 and Appendix A state all of this,
and Appendix E lists the survey's claims individually with their supporting and
contradicting evidence so that each can be checked. We would welcome the
reviewers' judgement on whether these declarations are adequate.

**Reproducibility.** The extracted comparison dataset with per-value
provenance, the analysis script, and a re-analysis of one system's released
generations are provided with the submission. Appendix F states precisely which
artifacts exist and which do not.

**Originality and conflicts.** The manuscript is original, is not under
consideration elsewhere, and has not been published previously.
**[Confirm competing interests, funding, and that all authors have approved
the submission and their CRediT roles.]**

We suggest as potential reviewers: **[NAMES, AFFILIATIONS, EMAILS]**. We
request exclusion of: **[IF ANY]**.

Yours sincerely,

**[CORRESPONDING AUTHOR NAME]**, on behalf of all authors
**[AFFILIATION]** · **[EMAIL]**
