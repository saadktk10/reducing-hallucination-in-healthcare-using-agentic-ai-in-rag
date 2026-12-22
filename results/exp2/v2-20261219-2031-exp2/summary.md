# Evaluation Summary: EXP2

- **Run ID**: `v2-20261219-2031-exp2`
- **Dataset**: `data\exp2_rag\pairs.jsonl` (n=200)
- **Verifiers Evaluated**: filter_b, rouge

## Main Classification Metrics

| Verifier | n | Parse Failures | Precision | Recall | F1 | 95% Bootstrap CI | FNR | FPR | AUROC |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| filter_b | 200 | 0 | 0.0303 | 0.1111 | 0.0476 | [0.0000, 0.1455] | 0.8889 | 0.1675 | 0.5643 |
| rouge | 200 | 0 | 0.1786 | 0.5556 | 0.2703 | [0.0741, 0.4571] | 0.4444 | 0.1204 | 0.8077 |

## Paired Significance Tests (McNemar Exact)

| Comparison | n | Both Correct | V1 Only | V2 Only | Both Incorrect | Statistic | p-value |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| filter_b_vs_rouge | 200 | 145 | 15 | 28 | 12 | 15.0 | 0.065994 |

## Stratified Breakdown: Retrieval Condition (Exp 2)

| Condition | Verifier | n | Precision | Recall | F1 | FNR | FPR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| normal | filter_b | 100 | 0.0000 | 0.0000 | 0.0000 | 1.0000 | 0.0421 |
| normal | rouge | 100 | 0.3333 | 0.4000 | 0.3636 | 0.6000 | 0.0421 |
| degraded | filter_b | 100 | 0.0345 | 0.2500 | 0.0606 | 0.7500 | 0.2917 |
| degraded | rouge | 100 | 0.1364 | 0.7500 | 0.2308 | 0.2500 | 0.1979 |
