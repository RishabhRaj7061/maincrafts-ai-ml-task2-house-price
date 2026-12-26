"""Why KNN needs scaling: square footage dwarfs bedroom count."""

import math

a = (1000, 2)   # sqft, bedrooms
b = (1100, 5)
c = (2000, 2)

def distance(p, q):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(p, q)))

print("raw distance a-b:", distance(a, b))
print("raw distance a-c:", distance(a, c))
print("Unscaled, b looks closer mainly because of sqft, not bedrooms.")
