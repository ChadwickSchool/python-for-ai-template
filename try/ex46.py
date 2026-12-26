# ex46.py
import numpy as np

scores = [88, 92, 79, 65]
a = np.array(scores)
print(a, a.shape, a.dtype)
print(a.sum(), a.mean(), a.max())

# Math on the whole array, with no loop.
print(a + 5)
print(a * 2)
print(a > 80)
print(scores * 2)        # a list does something else

# argsort gives positions, from the smallest value to the largest.
print(np.argsort(a))
print(np.argsort(a)[::-1][:2])

# Two dimensions: three students, four scores each.
table = np.array([[88, 92, 79, 65], [70, 75, 80, 85], [100, 60, 90, 95]])
print(table.shape)
print(table[0], table[0, 1])
print(table.mean(axis=1))

# The dot product: multiply position by position, then add.
weights = np.array([0.1, 0.2, 0.3, 0.4])
by_hand = 0
for score, weight in zip(table[0], weights):
    by_hand += score * weight
print(round(float(by_hand), 2), round(float(table[0] @ weights), 2))
print(table @ weights)
