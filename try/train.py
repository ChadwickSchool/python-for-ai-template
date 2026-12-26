# train.py
import joblib

from model import build
from mydata import TARGET, X, y

model = build()
model.fit(X, y)
joblib.dump(model, "model.joblib")
print("trained on", len(X), "rows to predict", TARGET)
