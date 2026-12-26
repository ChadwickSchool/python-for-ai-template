# ex62.py
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
GROUPS = 3

df = pd.read_csv("data/penguins.csv").dropna()
X = StandardScaler().fit_transform(df[FEATURES])

model = KMeans(n_clusters=GROUPS, n_init=10, random_state=0)
df["group"] = model.fit_predict(X)
print(df["group"].value_counts().sort_index().to_dict())
print(df.groupby("group")[FEATURES].mean().round(1))

# The species was never given to the model.
print(pd.crosstab(df["species"], df["group"]))

# How tight are the groups, for 1 to 6 groups?
for k in range(1, 7):
    print(k, round(KMeans(n_clusters=k, n_init=10, random_state=0).fit(X).inertia_))
