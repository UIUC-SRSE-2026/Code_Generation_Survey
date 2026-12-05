# Bibliography: references still needing a source check

`main.bib` holds 357 entries. 35 papers are still entered under more
than one key, accounting for 67 redundant references in the printed
reference list.

These were **not** merged automatically. In every case below the duplicate
entries disagree on the year, the venue, or both -- typically because one
entry cites the arXiv preprint and another the published version. Picking one
is an editorial decision about citation convention plus a factual claim about
where the work appeared, and neither can be settled without checking the
source. Merging them blind would put unverified publication data into the
manuscript.

## What to decide first

Agree one convention for the whole bibliography, then apply it:

- **Cite the published version** where one exists, falling back to arXiv
  otherwise. This is conventional for Information and Software Technology and
  is what most referees expect.
- **Cite the preprint** uniformly. Simpler, but loses venue information and
  looks careless in a journal submission.

The first option is recommended. Note that it requires checking each paper
below, because the repository's own entries disagree about where several of
them appeared.

## Worklist

For each group: keep one key, delete the rest, and repoint its citations.
`cites` is how many times each key is currently used, so the cheapest merge
target is usually the most-cited key.

### DiffuCoder: Understanding and Improving Masked Diffusion Models for Code Generation

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `gong2025diffucoder` | 29 | 2025 | arXiv preprint | 2506.20639 |
| `GongETAL2025DiffuCoder` | 23 | 2025 |  | 2506.20639 |
| `diffucoder2025` | 4 |  | arXiv preprint arXiv:2506.20639, year= |  |

### Dream-Coder 7B: An Open Diffusion Language Model for Code

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `xie2025dreamcoder` | 23 | 2025 | arXiv preprint | 2509.01142 |
| `XieETAL2025DreamCoder` | 20 | 2025 | arXiv |  |
| `dreamcoder2025` | 4 |  | arXiv preprint arXiv:2509.01142, year= |  |

### Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `arriola2025block` | 22 | 2025 | ICLR | 2503.09573 |
| `ArriolaETAL2025BlockDiffusion` | 8 | 2025 | ICLR |  |
| `blockdiffusion2025` | 4 |  | arXiv preprint, year=2025 |  |
| `arriola2025bd3lm` | 2 | 2025 | arXiv preprint arXiv:2503.09573 |  |

### Large Language Diffusion Models

Year disagreement: 2025 vs 2026. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `nie2025llada` | 20 | 2025 | Advances in Neural Information Process | 2502.09992 |
| `NieETAL2025LLaDA` | 6 | 2025 | NeurIPS |  |
| `llada2025` | 2 |  | arXiv preprint arXiv:2502.09992, year= |  |
| `nie2026large` | 2 | 2026 | Advances in Neural Information Process |  |

### Constrained Code Generation with Discrete Diffusion

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `ShaoETAL2026CDC` | 13 | 2026 | arXiv preprint arXiv:2605.16829 | 2605.16829 |
| `Shao2026CDC` | 5 | 2026 | arXiv preprint arXiv:2605.16829 |  |
| `cdc2026` | 3 |  | arXiv preprint arXiv:2605.16829, year= |  |
| `ShaoETAL26CDC` | 3 | 2026 | arXiv:2605.16829v1 |  |
| `shao2026constrained` | 2 | 2026 | arXiv preprint | 2605.16829 |

### Constrained Decoding of Diffusion LLMs with Context-Free Grammars

Year disagreement: 2025 vs 2026. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `MundlerETAL2025CFGDiffusion` | 5 | 2025 |  | 2508.10111 |
| `muendler2025constrained` | 5 | 2025 | arXiv preprint arXiv:2508.10111 |  |
| `mundler2025constraineddiffusion` | 4 | 2025 | arXiv preprint arXiv:2508.10111 |  |
| `MundlerETAL2026CFG` | 4 | 2026 | International Conference on Learning R | 2508.10111 |
| `cfgcd2025` | 3 |  | arXiv preprint arXiv:2508.10111, year= |  |
| `MuendlerETAL2025ConstrainedDLLM` | 3 | 2025 | NeurIPS |  |
| `MundlerETAL25CFGCD` | 2 | 2025 | arXiv:2508.10111v1 |  |

### DreamOn: Diffusion Language Models for Code Infilling Beyond Fixed-Size Canvas

Year disagreement: 2025 vs 2026. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `wu2026dreamon` | 11 | 2026 | ICLR | 2602.01326 |
| `WuETAL2026DreamOn` | 9 | 2026 | ICLR |  |
| `dreamon2026` | 4 |  | arXiv preprint arXiv:2602.01326, year= |  |
| `Dreamon2025` | 2 | 2025 |  |  |

### CodeFusion: A Pre-trained Diffusion Model for Code Generation

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `SinghETAL2023CodeFusion` | 13 | 2023 | EMNLP | 10.18653/v1/2023.emnlp-main. |
| `singh2023codefusion` | 5 | 2023 | EMNLP | 2310.17680 |
| `codefusion2023` | 2 |  | Proceedings of the 2023 Conference on  |  |

### Simple and Effective Masked Diffusion Language Models

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `sahoo2024simple` | 10 | 2024 | Advances in Neural Information Process |  |
| `sahoo2024mdlm` | 7 | 2024 | Advances in Neural Information Process |  |
| `mdlm2024` | 2 |  | arXiv preprint arXiv:2406.07524, year= |  |
| `SahooETAL2024MDLM` | 1 | 2024 | NeurIPS | 10.48550/arXiv.2406.07524 |

### Mercury: Ultra-Fast Language Models Based on Diffusion

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `khanna2025mercury` | 8 | 2025 | Industrial technical report | 2506.17298 |
| `mercury2025` | 6 |  | arXiv preprint arXiv:2506.17298, year= |  |
| `KhannaETAL2025Mercury` | 4 | 2025 |  | 10.48550/arXiv.2506.17298 |

### Structured Denoising Diffusion Models in Discrete State-Spaces

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `austin2021d3pm` | 10 | 2021 | Advances in Neural Information Process |  |
| `austin2021structured` | 2 | 2021 | Advances in neural information process |  |
| `AustinETAL2021StructuredDiffusion` | 1 | 2021 | NeurIPS |  |
| `d3pm2021` | 1 |  | Advances in Neural Information Process |  |
| `AustinETAL2021D3PM` | 1 | 2021 | NeurIPS | 10.48550/arXiv.2107.03006 |

### SWE-bench: Can Language Models Resolve Real-world GitHub Issues?

Year disagreement: 2023 vs 2024. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `jimenez2024swebench` | 5 | 2023 | ICLR | 2310.06770 |
| `swebench2023` | 5 |  | The Twelfth International Conference o |  |
| `JimenezETAL2024SWEBench` | 2 | 2024 | ICLR |  |

### TreeDiff: AST-Guided Code Generation with Diffusion LLMs

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `zeng2025treediff` | 8 | 2025 | arXiv preprint | 2508.01473 |
| `treediff2025` | 3 |  | arXiv preprint arXiv:2508.01473, year= |  |

### ReFusion: A Diffusion Large Language Model with Parallel Autoregressive Decoding

Year disagreement: 2025 vs 2026. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `LiETAL2026ReFusion` | 4 | 2026 | ICLR |  |
| `refusion2025` | 2 |  | arXiv preprint arXiv:2512.13586, year= |  |
| `LiETAL2025ReFusion` | 2 | 2025 | arXiv |  |
| `li2025refusion` | 1 | 2025 | arXiv preprint | 2512.13586 |

### Any-Order Flexible Length Masked Diffusion

Year disagreement: 2025 vs 2026. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `KimETAL2026FlexMDM` | 6 | 2026 | ICLR |  |
| `nie2025flexmdm` | 3 | 2025 | arXiv preprint arXiv:2509.01025 |  |

### Planned Diffusion

Year disagreement: 2025 vs 2026. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `israel2026planneddiffusion` | 5 | 2026 | International Conference on Learning R |  |
| `israel2026planned` | 2 | 2025 | ICLR | 2510.18087 |

### Speculative Refinement: A Hybrid Autoregressive Diffusion Decoding Strategy and Its Behavior Across Benchmarks

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `GuptaETAL2026SpeculativeRefinement` | 6 | 2026 | GEM | 10.18653/v1/2026.gem-main.33 |
| `specref2026` | 1 |  | Proceedings of the Fifth Workshop on G |  |

### d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `ZhaoETAL2025D1` | 5 | 2025 | Advances in Neural Information Process | 2504.12216 |
| `d12025` | 2 |  | arXiv preprint arXiv:2504.12216, year= |  |

### Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `lou2024sedd` | 4 | 2024 | International Conference on Machine Le |  |
| `sedd2023` | 2 |  | arXiv preprint arXiv:2310.16834, year= |  |
| `LouETAL2024SEDD` | 1 | 2024 | ICML | 10.48550/arXiv.2310.16834 |

### RepoCoder: Repository-Level Code Completion Through Iterative Retrieval and Generation

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `repocoder2023` | 3 |  | Proceedings of the 2023 Conference on  |  |
| `zhang2023repocoder` | 1 | 2023 | EMNLP | 2303.12570 |
| `ZhangETAL2023RepoCoder` | 1 | 2023 | EMNLP | 10.18653/v1/2023.emnlp-main. |
| `Zhang2023RepoCoderRC` | 1 | 2023 | Conference on Empirical Methods in Nat |  |

### BigCodeBench: Benchmarking Code Generation with Diverse Function Calls and Complex Instructions

Year disagreement: 2024 vs 2025. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `zhuo2024bigcodebench` | 4 | 2024 | ICLR | 2406.15877 |
| `ZhuoETAL2025BigCodeBench` | 2 | 2025 | ICLR |  |

### RustAssistant: Using LLMs to Fix Compilation Errors in Rust Code

Year disagreement: 2023 vs 2025. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `DeligiannisETAL2023RustAssistant` | 3 | 2025 | ICSE | 2308.05177 |
| `deligiannis2025rustassistant` | 2 | 2023 | ICSE | 2308.05177 |

### We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs

Year disagreement: 2024 vs 2025. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `spracklen2024package` | 2 | 2024 | USENIX | 2406.10279 |
| `spracklen2024packagehallucinations` | 2 | 2024 | arXiv preprint arXiv:2406.10279 |  |
| `SpracklenETAL2025PackageHallucinations` | 1 | 2025 | 34th USENIX Security Symposium (USENIX | 2406.10279 |

### Autoregressive Diffusion Models

Year disagreement: 2021 vs 2022. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `hoogeboom2022ardm` | 4 | 2022 | arXiv preprint arXiv:2110.02037 |  |
| `hoogeboom2021autoregressive` | 0 | 2021 | arXiv preprint arXiv:2110.02037 |  |

### Scaling Diffusion Language Models via Adaptation from Autoregressive Models

Year disagreement: 2024 vs 2025. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `gong2025diffullama` | 3 | 2024 | ICLR | 2410.17891 |
| `GongETAL2025DiffuLLaMA` | 1 | 2025 | ICLR | 10.48550/arXiv.2410.17891 |

### CrossCodeEval: A Diverse and Multilingual Benchmark for Cross-File Code Completion

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `ding2023crosscodeeval` | 3 | 2023 | NeurIPS | 2310.11248 |
| `crosscodeeval2023` | 1 |  | Thirty-seventh Conference on Neural In |  |

### Quantifying Contamination in Evaluating Code Generation Capabilities of Language Models

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `riddell2024quantifying` | 3 | 2024 | ACL | 2403.04811 |
| `contamination2024` | 1 |  | Findings of the Association for Comput |  |

### Beyond Next-Token Prediction: A Performance Characterization of Diffusion versus Autoregressive Language Models

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `kim2025beyond` | 2 | 2025 | arXiv preprint | 2510.04146 |
| `kim2025performance` | 1 |  | arXiv preprint arXiv:2510.04146, year= |  |

### CodeBERT: A Pre-Trained Model for Programming and Natural Languages

Year disagreement: 2020 vs 2020, pages=1536--1547, publisher=Association for Computational Linguistics. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `codebert2020` | 1 | 2020, pages=1536--1547, publisher=Association for Computational Linguistics | Findings of the Association for Comput | 10.18653/v1/2020.findings-em |
| `Feng2020CodeBERT` | 1 | 2020 | Findings of the Association for Comput |  |
| `FengETAL2020CodeBERT` | 0 | 2020 | EMNLP Findings | 10.18653/v1/2020.findings-em |

### CodeT5: Identifier-aware Unified Pre-trained Encoder-Decoder Models for Code Understanding and Generation

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `codet52021` | 1 |  | Proceedings of the 2021 Conference on  |  |
| `Wang2021CodeT5` | 1 | 2021 | Proceedings of the 2021 Conference on  |  |
| `WangETAL2021CodeT5` | 0 | 2021 | EMNLP | 10.18653/v1/2021.emnlp-main. |

### SWE-Bench+: Enhanced Coding Benchmark for LLMs

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `swebenchplus2024` | 1 |  | arXiv preprint arXiv:2410.06992, year= |  |
| `aleithan2024swebench` | 1 | 2024 | arXiv preprint | 2410.06992 |

### Teaching Large Language Models to Self-Debug

Year disagreement: 2023 vs 2024. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `ChenETAL2024SelfDebug` | 1 | 2024 | ICLR | 2304.05128 |
| `chen2023selfdebug` | 1 | 2023 | arXiv preprint arXiv:2304.05128 |  |

### RepairAgent: An Autonomous, LLM-Based Agent for Program Repair

Year disagreement: 2024 vs 2025. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `bouzenia2025repairagent` | 1 | 2025 | Proceedings of the 47th International  | 2403.17134 |
| `BouzeniaETAL2024RepairAgent` | 0 | 2024 |  | 2403.17134 |

### SSD-LM: Semi-autoregressive Simplex-based Diffusion Language Model for Text Generation and Modular Control

Year disagreement: 2022 vs 2023. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `HanETAL2022SSDLM` | 1 | 2022 | arXiv |  |
| `han2023ssd` | 0 | 2023 | Proceedings of the 61st Annual Meeting |  |

### Analog bits: Generating discrete data using diffusion models with self-conditioning

Year disagreement: 2022 vs 2023. Resolve against the source.

| key | cites | year | venue | eprint / doi |
|---|---:|---|---|---|
| `chen2023analogbits` | 1 | 2023 | The Eleventh International Conference  |  |
| `chen2022analog` | 0 | 2022 | arXiv preprint arXiv:2208.04202 |  |

