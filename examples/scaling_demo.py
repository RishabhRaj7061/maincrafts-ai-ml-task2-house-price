"""Fit a scaler on training rows only, then apply it to test rows."""

from sklearn.preprocessing import StandardScaler


def main() -> None:
    train = [[1000, 2], [1500, 3], [2000, 3], [2500, 4]]  # sqft, bedrooms
    test = [[1800, 3]]
    scaler = StandardScaler().fit(train)
    print("train mean:", scaler.mean_)
    print("scaled test row:", scaler.transform(test))


if __name__ == "__main__":
    main()
