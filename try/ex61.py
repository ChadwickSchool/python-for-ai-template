# ex61.py
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression

from mydata import METRIC, TARGET, X_test, X_train, prepare, scores

print("predict", TARGET, "scored by", METRIC)
print(len(X_train), "train rows,", len(X_test), "test rows put away")
for name, model in [("simplest guess", DummyRegressor()), ("first model", LinearRegression())]:
    five = scores(prepare(model))
    print(f"{name:14} {five.mean():.3f}  lowest {five.min():.3f} highest {five.max():.3f}")
