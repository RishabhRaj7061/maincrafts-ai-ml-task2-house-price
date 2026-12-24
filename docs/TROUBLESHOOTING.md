# Troubleshooting

## Module not found

Install dependencies in the active environment: `pip install -r requirements.txt`, and check the notebook kernel matches that environment.

## Dataset file not found

Run commands from the repository root so relative data paths resolve, and confirm the dataset is in the expected folder.

## Results differ from `docs/RESULTS.md`

Check the train/test split seed, library versions, and that preprocessing is fit on training data only. See `docs/REPRODUCIBILITY.md`.

## Memory or slow training

Reduce tree depth/estimators for a quick run, then restore full settings for final metrics.
