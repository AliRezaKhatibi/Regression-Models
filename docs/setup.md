# Setup and troubleshooting

## Local setup (recommended for scripts and research)

```bash
git clone https://github.com/AliRezaKhatibi/Regression-Models.git
cd Regression-Models
python -m venv .venv
```

Activate: Windows PowerShell `.venv\Scripts\Activate.ps1`; macOS/Linux `source .venv/bin/activate`. Then:

```bash
python -m pip install -r requirements-course.txt
python -m ipykernel install --user --name regression-academy --display-name "Regression Academy"
jupyter lab
```

Select the installed kernel and run notebooks from top to bottom. Python 3.11 is the CI target. No external dataset download is needed.

If imports fail, check `sys.executable` in a notebook cell and compare it with the Python interpreter in your virtual environment. To remove an obsolete kernel registration, run `jupyter kernelspec uninstall regression-academy`; this does not remove the virtual environment itself.

## Google Colab

Open the Colab link in a track index, or choose File → Open notebook → GitHub and enter the repository URL. If necessary run `%pip install "scikit-learn>=1.4,<2" "statsmodels>=0.14,<1"` in a new cell and restart the runtime. The notebooks are standalone. Relative links to local course files are easiest to use in GitHub or a clone.

## Verify the repository

From the repository root:

```bash
python -m pytest -q
python scripts/validate_course.py --execute --save
python scripts/validate_academy.py --execute --save
# One advanced family, or all 90 labs:
python scripts/validate_advanced.py --family 01 --execute --save
python scripts/validate_advanced.py --execute --save
python scripts/generate_visuals.py
python scripts/generate_academy_visuals.py
python scripts/benchmark_research.py --output .course-output/benchmark
```

Results are written under ignored .course-output or generated asset folders. CI runs advanced labs in three shards and publishes executed notebooks and numerical outputs as downloadable artifacts.

Run the generation and `--save` commands in a clean working tree or a disposable clone when you only want to inspect results. Use `git status --short` and `git diff --stat` afterward to identify any changed tracked files before committing or sharing the results.

## Common problems

| Symptom | Action |
|---|---|
| ModuleNotFoundError | Install requirements in the notebook's kernel environment. |
| Wrong Python | Check `sys.executable` in a notebook. |
| Windows activation restricted | Use `.venv\Scripts\python.exe -m pip install -r requirements-course.txt` directly. |
| Singular matrix | Use least squares/SVD; inspect rank and collinearity. |
| Strange validation score | Check units, target, split, pipeline and leakage. |
| Long runtime | Run one notebook at a time; do not silently reduce research repetitions in reported results. |
