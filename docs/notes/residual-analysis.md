# Residual Analysis

Residuals are actual minus predicted price; plotting them reveals model bias.

- A funnel shape means errors grow with price, suggesting a log transform of the target.
- Curvature against predicted price means the model misses a non-linear effect.
- A few huge residuals usually mark unusual houses worth inspecting individually.

See `residuals.png` and `actual_vs_predicted.png` in the repository root.
