# predict_car.py
import sys

import joblib
import pandas as pd

FEATURES = ["horsepower", "weight", "model_year"]

if len(sys.argv) != 4:
    print("Usage: uv run predict_car.py horsepower weight model_year")
    sys.exit(1)

model = joblib.load("cars.joblib")
car = pd.DataFrame([[float(x) for x in sys.argv[1:]]], columns=FEATURES)
print(f"{model.predict(car)[0]:.1f} miles per gallon")
