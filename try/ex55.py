# ex55.py
from keywords import keyword_search
from search import search

# Each question, and words that are only in the chunk with the answer.
QUESTIONS = [
    ("What channel is for emergencies?", "Channel 16 is for emergencies only"),
    ("Who is Paul Renner?", "caretaker, Paul Renner"),
    ("What does a red band mean?", "A red band means"),
    ("How long is the Ridge Trail?", "The Ridge Trail is 1.4 miles"),
    ("What phone company works there?", "North Sound Wireless"),
    ("Is it OK to bring my cat?", "a dog in a carrier is still a dog"),
    ("What if I get sick or cut myself?", "The first aid kit is in the kitchen"),
    ("Can I sleep late?", "Breakfast is at 6:30"),
    ("I am nervous about sailing when it is stormy", "above 25 knots"),
    ("How do I dry my hair?", "Hair dryers, kettles"),
]


def place(results, phrase):
    """1 if the right chunk came first, 2 if second, and so on. A dash if it is not there."""
    for position, (number, score, text) in enumerate(results, 1):
        if phrase in text:
            return position
    return "-"


wins = {"words": 0, "meaning": 0}
print("words meaning")
for question, phrase in QUESTIONS:
    by_words = place(keyword_search(question), phrase)
    by_meaning = place(search(question), phrase)
    wins["words"] += by_words == 1
    wins["meaning"] += by_meaning == 1
    print(f"{by_words:>5} {by_meaning:>7}  {question}")
print("right chunk in first place:", wins)
