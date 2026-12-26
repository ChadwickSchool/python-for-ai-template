# ex54.py
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
TARGET = "species"
SHOW = [1, 25, 100, 150, 233]

df = pd.read_csv("data/penguins.csv").dropna()
X_train, X_test, y_train, y_test = train_test_split(df[FEATURES], df[TARGET], test_size=0.3, random_state=0)
scaler = StandardScaler().fit(X_train)
train_scaled, test_scaled = scaler.transform(X_train), scaler.transform(X_test)

raw, scaled = [], []
for k in range(1, 234):
    model = KNeighborsClassifier(n_neighbors=k)
    raw.append(model.fit(X_train, y_train).score(X_test, y_test))
    scaled.append(model.fit(train_scaled, y_train).score(test_scaled, y_test))

print(" k   raw scaled")
for k in SHOW:
    print(f"{k:2} {raw[k - 1]:5.2f} {scaled[k - 1]:6.2f}")

plt.plot(range(1, 234), raw, label="raw")
plt.plot(range(1, 234), scaled, label="scaled")
plt.xlabel("neighbors that vote")
plt.ylabel("test accuracy")
plt.legend()
plt.savefig("plots/ex54_k.png")
