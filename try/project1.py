# project1.py
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

from mydata import CATEGORIES, METRIC, NUMBERS, TARGET, X_test, X_train, prepare, scores, y_train

NUMBER_TARGET = METRIC == "neg_mean_absolute_error"
if NUMBER_TARGET:
    guess, tree = DummyRegressor(), DecisionTreeRegressor(max_depth=3, random_state=0)
    print(y_train.describe().round(2))
else:
    guess, tree = DummyClassifier(), DecisionTreeClassifier(max_depth=3, random_state=0)
    print(y_train.value_counts(normalize=True).round(3))

print(len(X_train), "train rows,", len(X_test), "test rows")
print(f"score to beat {scores(prepare(guess)).mean():.3f}")

print("one column at a time:")
alone = {}
for column in NUMBERS + CATEGORIES:
    numbers = [column] if column in NUMBERS else []
    words = [column] if column in CATEGORIES else []
    alone[column] = scores(prepare(tree, numbers, words)).mean()
for column in sorted(alone, key=alone.get, reverse=not NUMBER_TARGET):
    print(f"{alone[column]:8.3f} {column}")
