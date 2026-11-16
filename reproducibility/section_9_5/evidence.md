# Evidence for Section 9.5

Source check: November 15, 2026. Numbers below are reported results unless explicitly identified as the survey's re-analysis. Comparisons across papers do not control for model, generation budget, prompting, or evaluation protocol.

| Source | Claim locations and checks |
| --- | --- |
| [PICARD](https://aclanthology.org/2021.emnlp-main.779/) | Results text: unusable Spider development predictions fall from 12% to 2%. Table 1: T5-3B execution accuracy with database content rises from 74.4% to 79.3%. The 10 pp and 4.9 pp changes measure different properties. |
| [CFG-CD v1](https://arxiv.org/abs/2508.10111v1) | Table 2: C++ results at 32 steps, including Con. versus Con.-. Table 5: Dream step ablation, including a negative test-pass change at 128 steps (24.5% to 24.1%). Section 4.1: grammar completion after decoding aborts. Appendix D: temperature, length, timeout, and incomplete C++ grammar. The re-analysis explicitly targets this preprint's released outputs; the work was subsequently accepted at ICLR 2026. |
| [LAVE v3](https://arxiv.org/abs/2602.00612v3) | Figure 3 and Section 3.2: 98.1% acceptance in the synthetic masked-prefix feasibility study. Tables 1 and 2: Dream C++ grammar gain 19.8 pp and functional gain 7.9 pp; four-model C++ functional gains 0.9 to 7.9 pp. The revision adds Java and Go. Table 5: the step-budget ablation is on JSON, not C++. Bibliography uses the published ACM article, DOI 10.1145/3832146. |
| [CDC v1](https://arxiv.org/abs/2605.16829v1) | Tables 1 and 2 and Section 6: functionality and security results. Appendix B.1: greedy pass@1, 256 steps, 512-token limit. Appendix B.3: generated-token counts and median edit sizes. Appendix C: learned surrogate, proposal correction, and remasking. Appendix C.4 permits either an exact oracle or a surrogate predicate without identifying the reported configuration. Appendix D: tolerant parsing, placeholders, feedback, and insertion. |
| [Beyond Execution v1](https://arxiv.org/abs/2605.17174v1) | Table 3: standalone reward results for both checkpoints. Section 4.1: rollout times. Sections 3 and Appendix A: parsing-gated Pylint reward. Appendix B: all-of-3 evaluation, 256-step rollouts, seed 42. No across-training-seed variance or output parse-rate table is supplied. |
| [VeriContest v2](https://arxiv.org/abs/2605.08553v2) | November 7 revision: 1,006 problems. Table 3: GPT-5.5 scores 97.51%, 57.16%, 13.82%, and 6.76% for code, specification, proof, and end-to-end generation. Figure 5 and Section 6.3: repair versus independent sampling on a separate 200-problem subset; repair is not better for every model. Section 5.2 distinguishes specification validation, test execution, and proof acceptance. |
| [Diffusion-Proof v1](https://arxiv.org/abs/2606.19315v1) | Section 2.4: verifier-guided repair of failed subgoal proofs. Table 1: MiniF2F 50.00% versus 43.85% for the AR baseline. The result includes correction calls after 32 initial proof samples. Table 1 says 32 corrections per eligible theorem; Appendix G says five additional rounds. The paper therefore does not support presenting the result as an equal-candidate-budget comparison. |

## Released evaluation code

Inspected CFG-CD commit `0908291ae5093fb6d2c648a307c246abd842dc1c` and LAVE commit `b4800d7ab3fb793f1a326066d017abd4ee163e46`.

- Both `eval/dllm/cpp/checker.py` files import the grammar checker from `constrained_diffusion.cfgs.cpp`. CFG-CD returns grammar acceptance as `syntax_ok` and compilation-plus-execution success as `passed_tests`; compile success is not a separate returned boolean.
- The two `constrained_diffusion/cfgs/cpp.py` files differ in two production rules (moving `VariableDef` from `BodyContent` to `Statement`) and a comment. LAVE also has a separate lookahead grammar under `cfgs_our/`. Shared evaluation machinery does not imply identical decoding constraints or statistically identical experiments.
- CFG-CD's evaluator strips the test harness for grammar checking but compiles the full extracted program to obtain test outcomes. The survey preserves that full extracted program for compilation.

## Limits that affect interpretation

CDC Table 5 reports 14 fixes and 16 regressions for CFG-CD on a Dream-Coder/HumanEval-X subset, while Table 1 reports a 3.7 pp aggregate pass@1 gain. Table 5 describes a subset without enough information to reconcile these figures. The section attributes the main results to Table 1, flags the discrepancy, and does not infer statistical significance from the correction counts.

The exploratory 30-example sample contains programs with multiple faults. A missing include or a duplicate `main` does not establish that the program would work after fixing that first diagnostic. The section uses directly inspectable examples and makes no prevalence claim or causal claim about grammar completion.

“Proof-level guarantee” means satisfaction of a formal specification under the proof system's assumptions. It does not imply that the specification captures natural-language intent. The research-gap statement is restricted to the reviewed studies; it does not claim that no relevant work exists anywhere in the literature.
