# ex60.py
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMBERS = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
CATEGORIES = ["species", "island"]
TARGET = "sex"

df = pd.read_csv("data/penguins.csv").dropna(subset=[TARGET])
df.loc[df.index[::10], "body_mass_g"] = None  # every tenth penguin was not weighed
X_train, X_test, y_train, y_test = train_test_split(df[NUMBERS + CATEGORIES], df[TARGET], test_size=0.3, random_state=0)
print("blanks in train:", X_train.isna().sum().sum(), "in test:", X_test.isna().sum().sum())

numbers = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
columns = ColumnTransformer([
    ("numbers", numbers, NUMBERS),
    ("words", OneHotEncoder(handle_unknown="ignore"), CATEGORIES),
])
model = make_pipeline(columns, LogisticRegression())
model.fit(X_train, y_train)

print(X_train.shape[1], "columns in,", columns.transform(X_train).shape[1], "columns out")
print(columns.get_feature_names_out().tolist())
filled = columns.named_transformers_["numbers"][0].statistics_
print("a blank mass becomes", filled[3])
print(f"train {model.score(X_train, y_train):.3f} test {model.score(X_test, y_test):.3f}")
print("five folds", cross_val_score(model, X_train, y_train, cv=5).round(3))

# A penguin nobody weighed, from an island that is not in the file.
new = pd.DataFrame([[45.0, 18.0, 200, None, "Gentoo", "Deception"]], columns=NUMBERS + CATEGORIES)
print(model.predict(new)[0], model.predict_proba(new).round(2))
print(model[-1].coef_.round(2))
