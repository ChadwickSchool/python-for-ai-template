# model.py
from sklearn.ensemble import RandomForestRegressor

from mydata import prepare


def build():
    """The model I chose in Project 3."""
    return prepare(RandomForestRegressor(random_state=0))
