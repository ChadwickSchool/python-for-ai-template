# ex68.py
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["horsepower", "weight", "model_year"]

cars = pd.read_csv("data/mpg.csv").dropna()
model = make_pipeline(StandardScaler(), RandomForestRegressor(random_state=0))
model.fit(cars[FEATURES], cars["mpg"])
joblib.dump(model, "cars.joblib")
print("trained on", len(cars), "cars and saved")
