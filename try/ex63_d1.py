# ex63.py
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

FEATURES = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]

df = pd.read_csv("data/penguins.csv").dropna()
X = StandardScaler().fit_transform(df[FEATURES])
groups = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)

pca = PCA(n_components=4)
flat = pca.fit_transform(X)
print(X.shape, "becomes", flat.shape)
print("spread kept", pca.explained_variance_ratio_.round(2), "total", pca.explained_variance_ratio_.sum().round(2))
