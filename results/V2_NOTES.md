# Filter B v2: what changed and why (2026-12-19)

Status: **candidate, not yet adopted.** `results/LATEST.json` still points at the v1 runs. Researchers decide whether v2 replaces v1 in the paper (Agent.md section 6: changing a frozen artifact needs a new version and a note in the paper).

## Why v1 was replaced

- `results/thresholds.json` (v1) froze Filter B at threshold `1.0`. With `score < threshold -> Hallucinated`, every pair is flagged: FPR = 1.0 on Exp 1 and Exp 2. The reported F1 values (0.6667 and 0.0861) are exactly the flag-everything values 2p/(1+p) at prevalence p = 0.5 and 0.045. ROUGE-L was nearly the same (FPR 0.99).
- Cause 1, input format: v1 fed the whole abstract (about 400–500 tokens) as one premise. On dev, median P(entailment) was about 0.001 for both classes. A small NLI model trained on 1–2 sentence premises answers "neutral" to almost everything. Dev AUROC was 0.53.
- Cause 2, tuning objective: maximizing F1 on a near-random scorer with balanced classes always picks flag-everything.
- Sanity check: the model scores clear entailment and contradiction pairs correctly (0.97–1.0), and `id2label` is read correctly. The model is not broken.

## v2 design (chosen on Exp 1 dev only; test and RAG were run once, after freezing)

| Setting | v1 | v2 |
| --- | --- | --- |
| Premise | token chunks of the full context | sliding windows of 2 context sentences (SummaC-style) |
| Sentence aggregation | min | mean |
| Threshold objective | max F1 | max Youden's J (TPR - FPR), tie-break lower FNR |
| Model | nli-deberta-v3-small | unchanged (v3-base tested on dev: best AUROC 0.76 < 0.79, about 3x slower) |
| ROUGE-L | max-F1 threshold | same Youden objective, for a fair baseline |

Selection: 36 variants (window 1/2/3, entailment / non-contradiction / e-c, min / mean) were compared by dev AUROC, and objectives were compared with question-grouped 5-fold CV on dev. Choosing among many variants on 100 dev pairs makes the dev numbers optimistic, so the test numbers are the honest estimate.

Config: `configs/config_v2.yaml`. Thresholds: `results/thresholds_v2.json`. Dev scores: `results/dev_tuning_v2/`.

Reproduce (Windows: map a short drive first, because the repo path exceeds MAX_PATH and transformers fails to import):

```
python -m src.run_verifiers --config configs/config_v2.yaml --split dev --verifier filter_b
python -m src.run_verifiers --config configs/config_v2.yaml --split dev --verifier rouge
python -m src.tune_thresholds --config configs/config_v2.yaml
python -m src.run_verifiers --config configs/config_v2.yaml --split test --verifier filter_b --run-id <id>
python -m src.run_verifiers --config configs/config_v2.yaml --split test --verifier rouge --run-id <id>
python -m src.evaluate --config configs/config_v2.yaml --exp exp1 --run-id <id>
```

(Filter A Exp 1 predictions were copied unchanged from the v1 run, because Filter A does not use a threshold.)

## Results

Exp 1 test (n = 400, run `v2-20261219-2031-exp1`, `tables/main_metrics.csv`):

| Verifier | F1 [95% CI] | Precision | Recall | FNR | FPR | Balanced acc. | AUROC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Filter B v2 | 0.643 [0.586, 0.691] | 0.707 | 0.590 | 0.410 | 0.245 | 0.673 | 0.743 |
| Filter B v1 | 0.667 (flag-all) | 0.500 | 1.000 | 0.000 | 1.000 | 0.500 | 0.549 |
| ROUGE-L v2 | 0.296 [0.235, 0.357] | 0.398 | 0.235 | 0.765 | 0.355 | 0.440 | 0.406 |
| Filter A | 0.714 [0.697, 0.729] | 0.558 | 0.990 | 0.010 | 0.785 | 0.603 | 0.838 |

McNemar (exact): B v2 vs A p = 0.060; B v2 vs ROUGE p < 0.001.

Exp 2 RAG (n = 200, 9 hallucinated, run `v2-20261219-2031-exp2`):

| Verifier | F1 [95% CI] | Recall | FPR | AUROC |
| --- | --- | --- | --- | --- |
| Filter B v2 | 0.048 [0.000, 0.146] | 0.111 (1/9) | 0.168 | 0.564 |
| ROUGE-L v2 | 0.270 [0.074, 0.457] | 0.556 (5/9) | 0.120 | 0.808 |

## Caveats for the researchers

- Exp 2 has only 9 positives, and its labels must be redone. `annotator_1.csv` and `annotator_2.csv` are byte-identical, so kappa = 1.0 is not a valid agreement measure. Exp 2 numbers are not interpretable until both researchers relabel independently.
- v2 makes more NLI calls per pair (one per answer sentence x context window), so the v1 latency (p50 332 ms) and RAM numbers no longer apply. Filter B timing must be re-measured under the Phase 5b checklist.
- The figures, REPORT.md, the site tiles and the manuscript still show v1.
