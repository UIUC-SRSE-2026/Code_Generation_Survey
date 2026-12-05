# Author contributions and proposed author order

This file records how the author order in `main.tex` was derived, so the ranking
can be challenged on its inputs rather than argued from impressions. It is
generated from the repository, not from recollection.

## What was measured

Author order is proposed on measured contribution to the **current** manuscript,
not on commit counts. Commit counts reward frequent pushes and punish people who
draft offline; they also credit text that was later rewritten away.

The primary signal is therefore **surviving prose**: every non-blank, non-comment
line of `Code_Generation_Survey/main.tex` as it now stands, attributed with
`git blame -w -M -C` (ignoring whitespace, following moved and copied lines), with
LaTeX structural lines, `\assignment` coordination markers and TikZ drawing
commands excluded so that only authored prose counts.

Four secondary signals are added, because a survey is not only prose:

| Signal | Weight | Rationale |
|---|---|---|
| Surviving prose words | 1 per word | the substance of the article |
| Tables authored | 300 words each | a comparability table is a research artifact, not formatting |
| Figures authored | 400 words each | figures here encode the taxonomy and the mechanisms |
| Equations authored | 120 words each | the formal problem statements in Sections 3 and 5 |
| Bibliography entries | 20 words each | source identification and verification effort |
| Sections led | 150 words each | `\assignment` lead responsibility |

The weights are judgement calls and are stated so they can be adjusted. Prose
dominates the ranking regardless of plausible reweighting; the secondary signals
only move adjacent positions.

Commits made by the integration work (branch merges, bibliography repair, format
conversion) are excluded from attribution entirely. They are maintenance, not
authorship.

## Measured contribution

| # | Author | Score | Prose words | Tables | Figures | Eqs | Bib entries | Sections led |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Jisan Ahmed | 11908 | 6648 | 5 | 5 | 1 | 37 | 6 |
| 2 | Amirkia Rafiei Oskooei | 10135 | 6435 | 3 | 0 | 0 | 110 | 4 |
| 3 | Akib Laam | 10072 | 7222 | 3 | 3 | 0 | 15 | 3 |
| 4 | Nazmus Sakib | 9212 | 6332 | 4 | 0 | 0 | 54 | 4 |
| 5 | Anika Islam | 8309 | 5809 | 3 | 0 | 4 | 11 | 6 |
| 6 | Devansh Upadhyay | 7928 | 6508 | 0 | 0 | 0 | 41 | 4 |
| 7 | Rahul Bharti | 6299 | 4129 | 3 | 0 | 1 | 20 | 5 |
| 8 | Tanishka Randive | 5090 | 3720 | 1 | 0 | 0 | 16 | 5 |
| 9 | Sachi Rao | 4697 | 2927 | 2 | 1 | 0 | 16 | 3 |
| 10 | Gayatri Sharma | 4180 | 2990 | 0 | 0 | 2 | 10 | 5 |
| 11 | Arushi Waddepalli | 3854 | 2674 | 0 | 0 | 0 | 29 | 4 |
| 12 | Pierre Ramez Francis | 2889 | 2149 | 1 | 0 | 0 | 7 | 2 |
| 13 | Laiba Atique | 2378 | 1308 | 2 | 0 | 0 | 16 | 1 |
| 14 | Sheikh Mostofa Amir Foisol | 2188 | 1678 | 1 | 0 | 0 | 3 | 1 |
| 15 | Shema Boris Benimana | 2145 | 1065 | 0 | 0 | 4 | 0 | 4 |
| 16 | Biruk Abza | 2016 | 1396 | 1 | 0 | 0 | 1 | 2 |
| 17 | Kalkidan Mengistu | 1900 | 1010 | 2 | 0 | 0 | 7 | 1 |
| 18 | Neevan Redkar | 1826 | 1276 | 0 | 0 | 0 | 5 | 3 |
| 19 | Shifa Yousaf | 694 | 144 | 0 | 1 | 0 | 0 | 1 |
| 20 | Evani Menon | 404 | 404 | 0 | 0 | 0 | 0 | 0 |
| 21 | Umang Gupta | 95 | 95 | 0 | 0 | 0 | 0 | 0 |

Total surviving prose attributed: roughly 66,700 words of a manuscript of about
73,000 words. The remainder is structural LaTeX, coordination markers and the
template.

## Contributions the table understates

Three contributions are worth more than their word count suggests, and the team
should weigh them directly rather than through the score.

**Shifa Yousaf** ranks 19th on words but produced `fig_4_3_taxonomy_overview.png`,
the Section 4.3 taxonomy overview figure that had been an open `\todo` since the
outline. A survey's organising figure carries disproportionate weight with
readers and referees.

**Pierre Ramez Francis** contributed the only executable secondary analysis in the
repository: `reproducibility/section_9_5/` contains `reanalyze_cfgcd.py` with
bootstrap effect estimates, paired-flip analysis, a reproduction check and
per-condition results. This is the only place where the survey re-derives a
result rather than restating one, and it is the model the Section 10.6
meta-analysis should follow.

**Amirkia Rafiei Oskooei** contributed 110 bibliography entries, more than a
quarter of the 406 in `main.bib`, alongside four led sections including the
synthesis sections that set the article's argumentative line.

## Identity reconciliation

Git identities were mapped to names as follows. Several required inference, and
any of these should be corrected if wrong:

| Git author | Resolved name | Basis |
|---|---|---|
| `getrichtoday09-star` | Devansh Upadhyay | commit "Devansh research sections"; branch `Devansh-Upadhyay-Sections` |
| `TheDeadcoder` | Nazmus Sakib | branch `Nazmus-Sakib/*` |
| `[Rahul Bharti]` | Rahul Bharti | literal brackets in the configured git name |
| `Shifa402` | Shifa Yousaf | branch `shifa-yousaf/4.3/lead` |
| `Neevs1` | Neevan Redkar | branch `neevan-redkar/*` |
| `Laam-bs23` | Akib Laam | branch `Akib_Laam/*` |
| `sachi-200` | Sachi Rao | branch `sachi-rao/*` |
| `kalkidan-hub` | Kalkidan Mengistu | branch `kalkidan-mengistu/*` |
| `birukabza` | Biruk Abza | branch `biruk-abza/*` |
| `amirkiarafiei` | Amirkia Rafiei Oskooei | branch `feat/amirkia-leads` |
| `Pierre Ramez` | Pierre Ramez Francis | branch `pr-francis/*`; `\assignment` says "Pierre Francis" |
| `umang23567` | Umang Gupta | branch `umang-7-2-review`; surname inferred and unconfirmed |

`Pierre Ramez` (git) and `Pierre Francis` (`\assignment`) were treated as one
person. If they are two people, the ranking changes.

## The corresponding author

Lize Shao is listed last as corresponding author on the basis of project
leadership: creating and administering the repository, defining the section
structure and assignment scheme, and directing the integration and submission
work. This does not appear in the measurement above, because every commit under
that git identity in `origin/main..integration` is integration maintenance
performed on their behalf, not authored prose. Git cannot see project
leadership; the measurement should not be read as implying its absence.

## Section leads with no manuscript contribution yet

Six people hold `\assignment` lead roles but have contributed no text:

| Lead | Sections owed | Status |
|---|---|---|
| Sumaiya Sinha | 4 | §1.4 Organization, §2.2 Search Strategy, §4.2 Historical Development, App. A Search Protocol |
| Daksh Kumar | 4 | §4.4 Master Table, App. B Extraction Schema, App. C Extended Tables |
| Yi Wei | 2 | §10.1 Evaluation Tasks, §10.6 Quantitative Meta-Analysis |
| Muhammad Hassan | 2 | §11.2 Where Evidence Is Inconclusive, App. E Claim Ledger |
| Asif Zubayer Palak | 2 | §3.1 Autoregressive Code Generation, §6.3 Code Data and Tokenization |
| Moaz Akram Khan | 1 | App. F Reproducibility Checklist |

This is the critical path. Every one of the 15 remaining stub sections belongs to
this group, and the stubs are concentrated in the systematic-review apparatus:
search protocol, extraction schema, claim ledger, reproducibility checklist and
the quantitative meta-analysis. Those are precisely the components on which
Information and Software Technology referees assess a secondary study, so the
article cannot be submitted while they are outstanding, regardless of how
complete the technical sections are.

Their author lines are commented out in `main.tex` and should be restored as
each section lands.

## Named as section support but not in the author list

Eighteen people are named in the manuscript's own `\assignment` coordination
lines, or in an integrator note, but do not appear in the author block:

Ahtashamul Haque, Ashank Kumar, Beg&uuml;m Atay, Derya Atasoy, Grace Theresa,
Hardik Iyer, Hridya Jain, Jyot Bhuptani, Kaustubh Neemkar, Kriish Chheda,
Naman Jha, Naol Taye Dibaba, Paolo Hadaie, Sadif Ahmed, Sheikh Rahat Mahmud,
Umang Aggarwal, Xiangyu Peng, and "Pierre Francis" (the same person as the
listed author Pierre Ramez Francis; not a separate individual).

None of the other seventeen has a single commit anywhere in the repository,
across any branch. On the measurement used in this file, which is surviving
prose attributed by `git blame`, their contribution is therefore zero.

That measurement is the wrong instrument for this question and should not be
used to settle it. A systematic review's labour is not all committed to git:
screening, reading papers in full, and filling the extraction schema leave no
trace in the repository, and Section 2.5 records that 152 papers were read in
full, which is far more reading than the commit history can account for. If
some of these people did that reading, they have a substantive claim to
authorship that this file cannot see.

One case is flagged explicitly inside the manuscript. Section 10.5 carries a
coordination note, visible only while `\showassignmentstrue` is set, recording
Paolo Hadaie as an additional support writer who contributed to that subsection
during drafting and was not on its assignment list. That note was written for
an integrator to act on and has not been acted on. It is reproduced here so it
is not lost when the coordination markers are switched off before submission.

**This is a decision for the team, not a measurement.** Before submission,
someone must ask each of these seventeen people what they contributed, and
apply the authorship criteria the group has agreed. Elsevier requires that
every listed author approve the submission and their CRediT roles, and
equally that nobody who meets the authorship criteria is omitted. Omitting a
contributor who did a share of the screening and extraction would be the more
serious error of the two, and it is the one the current list risks.

## A git identity not yet reconciled

`slz2003` appears as a commit author and is not mapped in the table above. It
is most likely Lize Shao, but this has not been confirmed. Confirm it before
the contribution figures are quoted anywhere.

## CRediT statement

Elsevier journals expect a CRediT contributor-roles statement. The measurement
above maps to CRediT roles as follows, and should be checked by each author
rather than taken as final:

- *Writing -- original draft*: all authors listed in the table, in proportion to
  the prose column.
- *Conceptualization, Methodology*: Lize Shao, plus the leads of Sections 2, 4
  and 10, who defined the research questions, the taxonomy axes and the
  comparability criteria.
- *Investigation, Data curation*: the bibliography and extraction effort, led by
  Amirkia Rafiei Oskooei, Nazmus Sakib, Devansh Upadhyay and Arushi Waddepalli.
- *Software, Formal analysis, Validation*: Pierre Ramez Francis, for the Section
  9.5 reanalysis.
- *Visualization*: Shifa Yousaf, Jisan Ahmed, Akib Laam, Sachi Rao.
- *Supervision, Project administration*: Lize Shao.

## Reproducing this analysis

```
git blame --line-porcelain -w -M -C HEAD -- Code_Generation_Survey/main.tex
git blame --line-porcelain -w -M -C HEAD -- Code_Generation_Survey/main.bib
```

Attribution reflects `integration` at the commit where this file was written.
Re-run after any substantial merge; the ranking will shift as the outstanding
sections land, and the six leads above are currently credited with nothing.
