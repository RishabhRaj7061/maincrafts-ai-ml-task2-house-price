"""Summarise residuals to spot systematic over- or under-prediction."""

actual = [150, 220, 280, 360, 420]
predicted = [160, 210, 300, 340, 400]
residuals = [a - p for a, p in zip(actual, predicted)]
print("residuals:", residuals)
print("mean residual (bias):", sum(residuals) / len(residuals))
print("largest miss:", max(residuals, key=abs))
