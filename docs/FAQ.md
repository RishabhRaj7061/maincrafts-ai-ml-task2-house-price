# FAQ

## Which model performed best?

See `docs/RESULTS.md` for the MAE, RMSE, and R2 comparison on the held-out test set.

## What do MAE, RMSE, and R2 mean?

- MAE: average absolute prediction error, in price units.
- RMSE: like MAE but penalises large errors more heavily.
- R2: fraction of price variance explained by the model; 1.0 is perfect.

## Can I use this to value a real house?

No. This is an educational model comparison trained on one dataset; see `docs/MODEL_CARD.md` for limitations.

## How do I rerun the experiment?

Follow `docs/REPRODUCIBILITY.md`.
