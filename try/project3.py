# project3.py
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsRegressor

from mydata import METRIC, X_train, prepare, scores, y_train

models = {
    "linear": LinearRegression(),
    "neighbors": KNeighborsRegressor(),
    "forest": RandomForestRegressor(random_state=0),
}
for name, model in models.items():
    five = scores(prepare(model))
    print(f"{name:10} {five.mean():.3f}  lowest {five.min():.3f} highest {five.max():.3f}")

# Tune two of them. The names are the step, two underscores, and the setting.
grids = {
    "neighbors": {"kneighborsregressor__n_neighbors": [3, 5, 10, 20]},
    "forest": {"randomforestregressor__max_depth": [4, 8, None], "randomforestregressor__min_samples_leaf": [1, 3, 10]},
}
for name, grid in grids.items():
    search = GridSearchCV(prepare(models[name]), grid, scoring=METRIC, cv=5)
    search.fit(X_train, y_train)
    print(f"{name:10} {abs(search.best_score_):.3f} with {search.best_params_}")
