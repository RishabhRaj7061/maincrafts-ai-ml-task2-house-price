"""Demonstrate a reproducible 80/20 train/test split."""

from sklearn.model_selection import train_test_split


def main() -> None:
    houses = list(range(100))  # stand-in row ids
    train, test = train_test_split(houses, test_size=0.2, random_state=42)
    print(len(train), len(test))
    print("test ids:", sorted(test))
    assert not set(train) & set(test), "train and test must not overlap"


if __name__ == "__main__":
    main()
