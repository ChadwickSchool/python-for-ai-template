# ex50.py
from corpus import by_paragraph, fixed, load, overlap

PHRASE = "A yellow band means it was moved here from Gannet Point."

text = load()
print(f"{len(text):,} characters")
for cut in (fixed, overlap, by_paragraph):
    chunks = cut(text)
    lengths = [len(chunk) for chunk in chunks]
    # A clean chunk starts with a capital letter and ends with a period.
    clean = [c for c in chunks if c.strip()[:1].isupper() and c.strip()[-1:] == "."]
    whole = sum(PHRASE in chunk for chunk in chunks)
    print(f"--- {cut.__name__}")
    print(f"{len(chunks)} chunks, {min(lengths)} to {max(lengths)} characters, {sum(lengths):,} in all")
    print(f"{len(clean)} start and end cleanly. The phrase is whole in {whole}")
    print("chunk 3:", repr(chunks[3][:70]), "...", repr(chunks[3][-40:]))
