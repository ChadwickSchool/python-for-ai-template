# ex65.py
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

df = pd.read_csv("data/sms.csv")
print(df["label"].value_counts().to_dict())
X_train, X_test, y_train, y_test = train_test_split(df["message"], df["label"], test_size=0.25, random_state=0)

model = make_pipeline(CountVectorizer(), MultinomialNB())
model.fit(X_train, y_train)
predicted = model.predict(X_test)
print(f"always ham {(y_test == 'ham').mean():.3f} model {model.score(X_test, y_test):.3f}")
print(pd.DataFrame(confusion_matrix(y_test, predicted), index=["is ham", "is spam"], columns=["says ham", "says spam"]))

# How much more common is each word in spam than in ham?
words = model[0].get_feature_names_out()
push = pd.Series(model[1].feature_log_prob_[1] - model[1].feature_log_prob_[0], index=words)
print("toward spam:", push.nlargest(10).index.tolist())
print("toward ham: ", push.nsmallest(10).index.tolist())

for message in ["Congratulations! Claim your free prize now", "are you coming to practice", "free at lunch?", "hey its me, can you send me 20 for lunch? ill pay you back"]:
    print(f"{model.predict_proba([message])[0, 1]:.3f} {message}")
