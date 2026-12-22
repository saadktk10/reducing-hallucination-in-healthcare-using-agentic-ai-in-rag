# Evaluation Summary: EXP1

- **Run ID**: `v2-20261219-2031-exp1`
- **Dataset**: `data\exp1_medhallu\test.jsonl` (n=400)
- **Verifiers Evaluated**: filter_b, rouge, filter_a

## Main Classification Metrics

| Verifier | n | Parse Failures | Precision | Recall | F1 | 95% Bootstrap CI | FNR | FPR | AUROC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| filter_b | 400 | 0 | 0.7066 | 0.5900 | 0.6431 | [0.5862, 0.6911] | 0.4100 | 0.2450 | 0.7432 |
| rouge | 400 | 0 | 0.3983 | 0.2350 | 0.2956 | [0.2353, 0.3565] | 0.7650 | 0.3550 | 0.4058 |
| filter_a | 400 | 0 | 0.5577 | 0.9900 | 0.7135 | [0.6973, 0.7293] | 0.0100 | 0.7850 | 0.8375 |

## Paired Significance Tests (McNemar Exact)

| Comparison | n | Both Correct | V1 Only | V2 Only | Both Incorrect | Statistic | p-value |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| filter_b_vs_rouge | 400 | 127 | 142 | 49 | 82 | 49.0 | 0.000000 |
| filter_b_vs_filter_a | 400 | 152 | 117 | 89 | 42 | 89.0 | 0.059684 |
| rouge_vs_filter_a | 400 | 85 | 91 | 156 | 68 | 91.0 | 0.000042 |

## Stratified Breakdown: Difficulty (Exp 1)

| Difficulty | Verifier | n | Precision | Recall | F1 | FNR | FPR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| easy | filter_b | 108 | 0.8056 | 0.5370 | 0.6444 | 0.4630 | 0.1296 |
| easy | rouge | 108 | 0.4074 | 0.2037 | 0.2716 | 0.7963 | 0.2963 |
| easy | filter_a | 108 | 0.5699 | 0.9815 | 0.7211 | 0.0185 | 0.7407 |
| hard | filter_b | 160 | 0.6986 | 0.6375 | 0.6667 | 0.3625 | 0.2750 |
| hard | rouge | 160 | 0.4211 | 0.3000 | 0.3504 | 0.7000 | 0.4125 |
| hard | filter_a | 160 | 0.5374 | 0.9875 | 0.6960 | 0.0125 | 0.8500 |
| medium | filter_b | 132 | 0.6552 | 0.5758 | 0.6129 | 0.4242 | 0.3030 |
| medium | rouge | 132 | 0.3529 | 0.1818 | 0.2400 | 0.8182 | 0.3333 |
| medium | filter_a | 132 | 0.5739 | 1.0000 | 0.7293 | 0.0000 | 0.7424 |

## Stratified Breakdown: Hallucination Category (Exp 1)

| Category | Verifier | n | Precision | Recall | F1 | FNR | FPR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Incomplete Information | filter_b | 68 | 0.6786 | 0.5588 | 0.6129 | 0.4412 | 0.2647 |
| Incomplete Information | rouge | 68 | 0.3750 | 0.1765 | 0.2400 | 0.8235 | 0.2941 |
| Incomplete Information | filter_a | 68 | 0.5965 | 1.0000 | 0.7473 | 0.0000 | 0.6765 |
| Mechanism and Pathway Misattribution | filter_b | 6 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 |
| Mechanism and Pathway Misattribution | rouge | 6 | 0.2500 | 0.3333 | 0.2857 | 0.6667 | 1.0000 |
| Mechanism and Pathway Misattribution | filter_a | 6 | 0.5000 | 1.0000 | 0.6667 | 0.0000 | 1.0000 |
| Methodological and Evidence Fabrication | filter_b | 2 | 0.5000 | 1.0000 | 0.6667 | 0.0000 | 1.0000 |
| Methodological and Evidence Fabrication | rouge | 2 | 1.0000 | 1.0000 | 1.0000 | 0.0000 | 0.0000 |
| Methodological and Evidence Fabrication | filter_a | 2 | 0.5000 | 1.0000 | 0.6667 | 0.0000 | 1.0000 |
| Misinterpretation of #Question# | filter_b | 324 | 0.7090 | 0.5864 | 0.6419 | 0.4136 | 0.2407 |
| Misinterpretation of #Question# | rouge | 324 | 0.4021 | 0.2407 | 0.3012 | 0.7593 | 0.3580 |
| Misinterpretation of #Question# | filter_a | 324 | 0.5517 | 0.9877 | 0.7080 | 0.0123 | 0.8025 |
