# Start here | Regression Academy

![Learning route](assets/academy/roadmap.svg)

This is a self-study course, practical laboratory and reproducible research starter. You do not have to know all of mathematics before running your first model.

## Step 0 — Set up once

1. Read [setup](docs/setup.md). Choose local Jupyter or Colab.
2. Open [orientation notebook](notebooks/00_orientation.ipynb). Run every cell.
3. Create a personal study log: date, lesson, question, prediction, result, next action.

## Step 1 — Build mathematical foundations

Work through [M01–M08](math/README.md) in order. If you already know linear algebra, calculus and probability, use the worked examples as a diagnostic and revisit topics you cannot explain.

## Step 2 — Learn the core models

Open [the 18 core lessons](notebooks/README.md), beginning with lesson 01. For every lesson: read the [matching guide](docs/README.md), solve the [worked examples](docs/worked_examples.md) without looking at the answer first, run the notebook, alter one assumption, write a conclusion.

## Step 3 — Solve practical problems

Complete [A01–A10](applied/README.md), then run the scripts in [examples](examples/README.md). Focus on data preparation, uncertainty, diagnostics, grouped observations and deployment-like validation.

## Step 4 — Learn to conduct research

Complete [R01–R08](research/README.md). Read the [research protocol](research/protocol.md), use the benchmark CLI and write a report with fold-level results, assumptions and limitations.

## Step 5 — Advanced experimental laboratory (optional deep study)

Open [15 advanced experiment families](advanced/README.md). Each family contains six scenarios with controlled configurations, equations, executable plots and research questions. Choose families related to your goal; do not feel obliged to run all 90 before the first capstone.

## Step 6 — Capstone and self-assessment

Use [capstone brief](docs/capstone_project.md) and [assessment rubric](docs/assessment.md). Run [the course validation](docs/setup.md#verify-the-repository), save your evidence and explain your decisions. The final test set must remain untouched during tuning.

## Suggested schedules (estimates, not requirements)

| Path | Weeks | Sequence |
|---|---:|---|
| Beginner | 12 | 1–2 math; 3–7 core; 8–10 applied; 11 research essentials; 12 capstone |
| Practitioner | 6 | orientation; core review; applied labs; research essentials; project |
| Researcher | 8 | math review; core diagnostics; applied uncertainty; research labs; benchmark; report |

## Extended study schedule

The 135-notebook curriculum consists of orientation (1), math (8), core (18), applied (10), research (8), and advanced experiments (90). The 6–12 week schedules above cover the 45-notebook academy selectively; for the full advanced track, add about 15 weeks at one family per week. These are illustrative schedules, not completion promises.

## Completion checklist

- [ ] Run orientation and understand shapes and splits.
- [ ] Explain least squares, residuals, gradients and regularization.
- [ ] Fit and evaluate a baseline and competing model without leakage.
- [ ] Interpret residual diagnostics and prediction uncertainty.
- [ ] Match split design to independent units or time.
- [ ] Produce a reproducible benchmark and disclose limitations.

[Return to repository](README.md)


## Practice datasets

At any stage, choose a problem from the [Synthetic Regression Data Atlas](data/synthetic/README.md). Begin with S001–S010 for linear models; move to nonlinear, robust, high-dimensional, count, temporal, shifted and multioutput families as your learning progresses.
