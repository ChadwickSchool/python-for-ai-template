# ex51.py
import json
import os
import time

import numpy as np

start = time.perf_counter()
index = np.load("index.npy")
with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)
print(f"loaded in {time.perf_counter() - start:.4f} seconds, with no call to the API")
print(index.shape, len(chunks), "chunks")
print(f"{os.path.getsize('index.npy'):,} bytes, {index.nbytes // index.size} for each number")

# Chunks most like chunk 2, the morning boat.
scores = index @ index[2]
for place in np.argsort(scores)[::-1][:4]:
    print(f"{scores[place]:.3f} [{place}] {chunks[place].splitlines()[0]}")
