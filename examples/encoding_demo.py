"""One-hot encode a neighbourhood column, ignoring unseen categories."""

from sklearn.preprocessing import OneHotEncoder

train = [["North"], ["South"], ["North"], ["East"]]
encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False).fit(train)
print(encoder.categories_)
print(encoder.transform([["South"], ["West"]]))  # West was never seen in training
