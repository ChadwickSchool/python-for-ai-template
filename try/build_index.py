# build_index.py
import json

import numpy as np

from corpus import by_paragraph, load
from vectors import embed

chunks = by_paragraph(load())
tables = []
for start in range(0, len(chunks), 100):
    tables.append(embed(chunks[start:start + 100]))
    print(min(start + 100, len(chunks)), "of", len(chunks), "embedded")
index = np.vstack(tables)

np.save("index.npy", index)
with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=1)
print("saved", index.shape)
