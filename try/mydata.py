# mydata.py
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

FILE = "data/mpg.csv"
TARGET = "mpg"
NUMBERS = ["cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year"]
CATEGORIES = ["origin"]
METRIC = "neg_mean_absolute_error"

df = pd.read_csv(FILE).dropna(subset=[TARGET])
if len(df) > 5000:
    df = df.sample(5000, random_state=0)
X = df[NUMBERS + CATEGORIES]
y = df[TARGET]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)


def prepare(model, numbers=NUMBERS, categories=CATEGORIES):
    """Put the repairs in front of a model."""
    fix_numbers = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    fix_words = make_pipeline(SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore"))
    columns = ColumnTransformer([("numbers", fix_numbers, numbers), ("words", fix_words, categories)])
    return make_pipeline(columns, model)


def scores(model):
    """Five cross-validated scores on the train rows."""
    return abs(cross_val_score(model, X_train, y_train, cv=5, scoring=METRIC))
