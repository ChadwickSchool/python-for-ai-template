# predict.py
import joblib
import pandas as pd

from mydata import CATEGORIES, NUMBERS, TARGET

model = joblib.load("model.joblib")
answers = {}
for column in NUMBERS:
    answers[column] = float(input(column + "? "))
for column in CATEGORIES:
    answers[column] = input(column + "? ")
answer = model.predict(pd.DataFrame([answers]))[0]
if isinstance(answer, float):
    answer = round(answer, 1)
print(TARGET, "is probably", answer)
