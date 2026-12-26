# ex67.py
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]

df = pd.read_csv("data/penguins.csv").dropna()
X = pd.get_dummies(df[FEATURES + ["species"]])
folds = KFold(n_splits=5, shuffle=True, random_state=0)
model = make_pipeline(StandardScaler(), LogisticRegression())

# Every penguin is predicted once, by a model that never saw it.
df["predicted"] = cross_val_predict(model, X, df["sex"], cv=folds)
df["wrong"] = df["predicted"] != df["sex"]
print(f"accuracy {1 - df['wrong'].mean():.3f}")

for group in ["species", "sex", ["species", "sex"]]:
    table = df.groupby(group)["wrong"].agg(["size", "sum", "mean"]).round(3)
    table.columns = ["penguins", "wrong", "error rate"]
    print(table)
