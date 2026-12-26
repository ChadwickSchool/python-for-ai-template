# project2.py
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor

from mydata import CATEGORIES, METRIC, NUMBERS, prepare, scores

if METRIC == "neg_mean_absolute_error":
    forest = RandomForestRegressor(n_estimators=50, random_state=0)
else:
    forest = RandomForestClassifier(n_estimators=50, random_state=0)

everything = scores(prepare(forest)).mean()
print(f"{everything:8.3f} with every column")
for column in NUMBERS + CATEGORIES:
    numbers = [c for c in NUMBERS if c != column]
    words = [c for c in CATEGORIES if c != column]
    without = scores(prepare(forest, numbers, words)).mean()
    print(f"{without:8.3f} without {column}")
