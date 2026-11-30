# Capstone project: reproducible regression study

**Goal:** choose a regression problem and produce a defensible report, not just the highest score. Use the bundled diabetes dataset, synthetic housing example, or a public dataset with documented license and independent units.

| Milestone | Deliverable |
|---|---|
| 1. Define | Question, target units, prediction time, intended population, primary metric |
| 2. Audit | Data dictionary, missingness, duplicate/group/time audit, data provenance |
| 3. Split | Fixed outer folds or untouched holdout; justify IID/group/time strategy |
| 4. Baseline | Mean/median/persistence as appropriate; simple linear model |
| 5. Compare | At least three models with identical evaluation folds and explicit tuning budgets |
| 6. Diagnose | Residuals, subgroup error, outliers, learning curve, limitations |
| 7. Uncertainty | Paired differences; suitable interval or simulation with assumptions |
| 8. Reproduce | Environment, seed, command, raw result table and generated figures |
| 9. Report | Conclusions, failure modes, negative results, ethical and practical limits |

Never claim causal effects from a predictive benchmark. Do not publish private data. See [rubric](assessment.md) and [research protocol](../research/protocol.md).
