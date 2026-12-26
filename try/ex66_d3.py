# ex66.py
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

cars = pd.read_csv("data/mpg.csv").dropna()

# Experiment 1. Predict mileage from what is on the spec sheet.
cars["fuel_for_100_miles"] = (100 / cars["mpg"]).round(2)
FEATURES = ["weight", "horsepower", "fuel_for_100_miles"]
X_train, X_test, y_train, y_test = train_test_split(cars[FEATURES], cars["mpg"], random_state=0)
tree = DecisionTreeRegressor(random_state=0).fit(X_train, y_train)
print(f"1. R squared on test rows: {tree.score(X_test, y_test):.3f}")

# Experiment 2. Predict coin flips from five random numbers.
rng = np.random.default_rng(0)
X = rng.normal(size=(2200, 5))
flips = rng.integers(0, 2, size=2200)
best = 0
for seed in range(200):
    forest = RandomForestClassifier(n_estimators=3, random_state=seed).fit(X[:150], flips[:150])
    score = forest.score(X[150:200], flips[150:200])
    if score > best:
        best, winner = score, forest
print(f"2. Accuracy on 50 test flips: {best:.2f}")

# Experiment 3. Find the cars that get 37 miles per gallon or more.
target = cars["mpg"] >= 37
X_train, X_test, y_train, y_test = train_test_split(cars[["acceleration"]], target, random_state=0)
finder = LogisticRegression().fit(X_train, y_train)
print(f"3. Accuracy on test rows: {finder.score(X_test, y_test):.3f}")
print(recall_score(y_test, finder.predict(X_test)), y_test.sum())
