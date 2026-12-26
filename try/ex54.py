# ex54.py
import json

import chromadb
import numpy as np

from vectors import embed

index = np.load("index.npy")
with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)

database = chromadb.PersistentClient(path="chroma")
shelf = database.get_or_create_collection("handbook", embedding_function=None, metadata={"hnsw:space": "cosine"})
shelf.upsert(
    ids=[str(number) for number in range(len(chunks))],
    embeddings=index.tolist(),
    documents=chunks,
    metadatas=[{"words": len(chunk.split()), "safety": "channel 16" in chunk.lower() or "manager" in chunk} for chunk in chunks],
)
print(shelf.count(), "chunks on the shelf")

question = embed(["What should I do in an emergency?"])[0].tolist()


def show(**filters):
    found = shelf.query(query_embeddings=[question], n_results=3, **filters)
    for text, distance, facts in zip(found["documents"][0], found["distances"][0], found["metadatas"][0]):
        print(f"  {distance:.3f} {facts} {text.splitlines()[0]}")


print("no filter")
show()
print("only chunks about safety")
show(where={"safety": True})
print("only short chunks")
show(where={"words": {"$lt": 45}})
