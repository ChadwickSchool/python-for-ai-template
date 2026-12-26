# ex69.py
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

HIDDEN = 200

digits = load_digits()
X = digits.data / 16  # pixels go from 0 to 16
X_train, X_test, y_train, y_test = train_test_split(X, digits.target, test_size=0.25, random_state=0)
print(X_train.shape, X_test.shape)

network = MLPClassifier(hidden_layer_sizes=(HIDDEN,), max_iter=1000, random_state=0)
network.fit(X_train, y_train)
weights = sum(w.size for w in network.coefs_ + network.intercepts_)
print("numbers to learn", weights, "passes over the data", network.n_iter_)
print(f"train {network.score(X_train, y_train):.3f} test {network.score(X_test, y_test):.3f}")

predicted = network.predict(X_test)
wrong = [i for i in range(len(y_test)) if predicted[i] != y_test[i]]
print(len(wrong), "wrong of", len(y_test))

fig, axes = plt.subplots(2, 5, figsize=(10, 5))
for ax, i in zip(axes.flat, wrong):
    ax.imshow(X_test[i].reshape(8, 8), cmap="gray_r")
    ax.set_title(f"is {y_test[i]}, says {predicted[i]}")
    ax.axis("off")
plt.savefig("plots/ex69_wrong.png")
