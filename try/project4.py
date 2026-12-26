# project4.py
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import get_scorer

from model import build
from mydata import METRIC, TARGET, X_test, X_train, y_test, y_train

GROUP = "origin"

model = build()
model.fit(X_train, y_train)
predicted = model.predict(X_test)
print(f"test score {abs(get_scorer(METRIC)(model, X_test, y_test)):.3f}")

rows = X_test.copy()
rows[TARGET] = y_test
rows["predicted"] = predicted
rows["miss"] = (rows[TARGET] - rows["predicted"]).abs()
print(rows.groupby(GROUP)["miss"].agg(["size", "mean"]).round(2))

worst = rows.nlargest(20, "miss").round(1)
worst.to_csv("worst.csv")
print(worst.head(5).T)

plt.scatter(rows["predicted"], rows[TARGET])
plt.axline((y_test.mean(), y_test.mean()), slope=1, color="black")
plt.xlabel("predicted " + TARGET)
plt.ylabel("real " + TARGET)
plt.savefig("plots/project4.png")
