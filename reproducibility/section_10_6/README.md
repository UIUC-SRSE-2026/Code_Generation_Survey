# Section 10.6 — structured quantitative synthesis

## What this is

`comparisons.csv` is every quantitative comparison Section 10.6 relies on, one
row per reported comparison, with the table or prose location in `main.tex`
that supplies it. `analyze_comparisons.py` reads it and writes `results/`.

```
python3 analyze_comparisons.py
```

No third-party dependencies; Python 3.8+.

## Why there is no pooled effect size

The rows are not exchangeable. Base models, training corpora, decoding budgets,
serving stacks and benchmark versions differ between them, and 45 of 46 rows
carry no dispersion estimate. A random-effects summary over these rows would
have no referent: it would average a 2B-scale blockwise conversion against an
8B instruction-tuned editing model against a grammar-constrained sampler. The
script therefore reports the distribution of the evidence, within-study effect
sizes, the stability of the effect's sign inside single studies, and each
margin against the sampling uncertainty of its benchmark. It does not pool.

## Provenance

`source_table` names the `\label` of the originating table in `main.tex`, or
`prose-secN` where the number appears in running text. `survey_derived` rows
come from this survey's own re-analysis in `../section_9_5/`, not from the
original paper. Numbers are transcribed exactly as the manuscript states them;
where a paper reports only a delta, the baseline and treatment columns are
empty rather than back-computed.

## Columns

| column | meaning |
|---|---|
| `contrast_type` | `cross_paradigm` (autoregressive against diffusion or hybrid), `diffusion_internal` (a diffusion model against itself plus an intervention), `ar_internal`, `survey_derived`, `non_code` |
| `comparability` | `direct`, `partial`, `non`, applying the criteria of Section 10.4 |
| `mismatch` | the specific factor that is not matched, where comparability is not `direct` |
| `delta_pp` | treatment minus baseline in percentage points; empty where the metric is a ratio or the units are not percentages |

## The sampling-uncertainty bound

For a benchmark of `n` problems scored as a proportion, `results/sampling_floor.csv`
reports the unpaired normal-approximation 95% half-width

    H = 1.96 * sqrt( p1(1-p1)/n + p2(1-p2)/n )

Both arms are scored on the same problems, so the paired half-width is smaller
than `H` **whenever per-problem outcomes are non-negatively correlated**. That is
very likely here, since problem difficulty is shared, but it is an assumption
and not a consequence of shared problems alone, and it is least safe for an
intervention that fixes one set of problems while breaking another. No paper
reports the discordant counts, so `H` is used as an upper bound on the
uncertainty. It follows that the count of margins below `H` is itself an **upper
bound** on how many are indistinguishable from sampling variation, not a
conservative estimate of that number: using the larger bound maximises the
count. `results/sampling_floor.csv` flags the rows where a paired interval is
available and excludes zero despite the margin falling below `H`, which shows
directly how loose the bound is.

`H` models **problem sampling only**. It does not model decoding randomness, and
the two are not the same: under greedy decoding the per-problem outcome is
deterministic and the only variation is which problems the benchmark contains,
whereas rows sampled at non-zero temperature over several seeds carry decoding
variance that a single binomial does not represent. Treating a reported rate as
a binomial proportion also requires the benchmark's problems to stand for a
wider population of problems, which for a fixed hand-written benchmark is an
assumption worth stating. Only benchmarks whose problem count the manuscript
states are included; others are omitted rather than assumed.

## Limits

Single-reviewer extraction, consistent with Section 2.4. The classification of
a comparison as `direct`, `partial` or `non` is the reviewer's judgement against
stated criteria, not a measured quantity, and it is the column most exposed to
disagreement. The dataset covers the comparisons the survey cites; it is not a
census of every number in the corpus.
