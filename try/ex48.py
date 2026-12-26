# ex48.py
import numpy as np

from vectors import embed

with open("data/sentences.txt", encoding="utf-8") as f:
    sentences = [line.strip() for line in f]

table = embed(sentences)
print(table.shape)
print(table[0][:5].round(4))
print("length of the first vector:", round(float(np.linalg.norm(table[0])), 3))

dog = sentences.index("The dog slept on the porch all afternoon.")
puppy = sentences.index("A puppy needs to go outside every few hours.")
rates = sentences.index("Interest rates went up again this month.")
print(f"dog and puppy {table[dog] @ table[puppy]:.3f}")
print(f"dog and rates {table[dog] @ table[rates]:.3f}")

# Every sentence against every other sentence, in one step.
all_pairs = table @ table.T
print(all_pairs.shape)
np.fill_diagonal(all_pairs, 0)
first, second = np.unravel_index(all_pairs.argmax(), all_pairs.shape)
print(f"closest pair {all_pairs[first, second]:.3f}: {sentences[first]} {sentences[second]}")
np.save("sentences.npy", table)
