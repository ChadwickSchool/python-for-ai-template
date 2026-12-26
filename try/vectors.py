# vectors.py
import numpy as np

from llm import client, log

EMBEDDER = "text-embedding-3-small"


def embed(texts):
    """Turn a list of texts into an array with one row for each text."""
    reply = client.embeddings.create(model=EMBEDDER, input=texts)
    log(EMBEDDER, reply.usage.prompt_tokens, 0)
    return np.array([item.embedding for item in reply.data])
