# ex61.py
from agent import run
from tools import DESCRIPTIONS, FUNCTIONS, describe


def wind_speed(place):
    raise ConnectionError("the weather station did not answer")


def next_page(page):
    return f"This is page {page}. The answer is on page {page + 1}."


FUNCTIONS["wind_speed"] = wind_speed
FUNCTIONS["next_page"] = next_page
DESCRIPTIONS += [
    describe("wind_speed", "Get the wind speed right now, in knots, at a place.", place={"type": "string"}),
    describe("next_page", "Read one page of the captain's diary.", page={"type": "integer"}),
]


def show(question, **settings):
    answer, calls = run(question, FUNCTIONS, DESCRIPTIONS, **settings)
    print("Q:", question)
    for step, name, arguments, result in calls:
        print(f"  step {step}: {name} {arguments} gives {result[:70]!r}")
    print("A:", answer)
    print()


show("Will the Tern Rock boat run right now? Check the wind at the harbor.")
show("What is 12 divided by 0?")
show("The captain's diary says where the key is. Start at page 1 and keep reading until you find it.")
