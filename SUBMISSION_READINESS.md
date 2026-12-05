# Submission readiness

**The authoritative checklist is now
[`submission/SUBMISSION_CHECKLIST.md`](submission/SUBMISSION_CHECKLIST.md).**
This file previously duplicated it and is kept only as a short status summary,
so that the two cannot drift apart.

Target: *Information and Software Technology* (Elsevier, INFSOF), via Editorial
Manager.

## Where the manuscript stands

Roughly 76,000 words, 218 pages in Elsevier review format, 339 references.
Builds from a clean directory with no LaTeX errors, no BibTeX errors and no
undefined citations or references, in both the repository layout and the flat
layout Editorial Manager requires.

```
cd Code_Generation_Survey
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

All fifteen previously outstanding sections and appendices are written, and no
`\todo` markers remain.

## What still blocks submission

Ten items need a person and nobody else can do them: affiliations, the
corresponding author's address, CRediT role confirmation, the competing-interest
and funding declarations, the generative-AI disclosure, the data-availability
URL, approval to submit, the decision about the six leads who contributed no
text, and suggested reviewers. Each is marked in red in the manuscript so it
cannot reach a referee unnoticed.

Ten further items are identified but unfinished. The largest are the 157
bibliography entries that have not yet been checked against an authoritative
source, the 32 entries whose year disagrees with their source, the incomplete
coverage audit, and the two in-scope papers that audit found missing from the
corpus. `submission/SUBMISSION_CHECKLIST.md` lists all twenty with their
current state.

## Before generating the submission PDF

Set `\showassignmentsfalse` in `main.tex`. It currently prints a purple
Lead/Support line under every section, and one of those lines carries a
coordination note that has been copied into `AUTHOR_CONTRIBUTIONS.md` so it is
not lost when the markers are switched off.

Then run `submission/package_for_em.sh`, which produces the flat directory
Editorial Manager needs.

## Still unverified

The official Guide for Authors could not be retrieved; the ScienceDirect
endpoint refuses automated requests. The formatting requirements applied here
come from an indexed copy of that page. Someone should open it in a browser and
confirm the points listed at the end of `submission/SUBMISSION_CHECKLIST.md`.
