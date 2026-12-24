# Contributing

Thanks for improving the house price prediction project.

## Setup

```bash
pip install -r requirements.txt
python src/main.py
```

## Guidelines

- Keep notebooks reproducible: restart the kernel and run all cells before committing.
- Report metrics (MAE, RMSE, R2) for every model change and update `docs/RESULTS.md`.
- Do not commit large datasets or trained model binaries; describe how to obtain/regenerate them.
- One focused change per pull request.
