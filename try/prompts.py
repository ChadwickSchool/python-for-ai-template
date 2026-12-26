# prompts.py


def summary_prompt(text, sentences=2):
    """Ask for a summary of a certain length."""
    unit = "sentence" if sentences == 1 else "sentences"
    return f"Summarize the text between the lines in {sentences} {unit}.\n---\n{text.strip()}\n---"


def label_prompt(message, labels):
    """Ask for exactly one label from a list."""
    choices = ", ".join(labels)
    return f"Label this message with one of these: {choices}.\nReply with the label only.\n\nMessage: {message}\nLabel:"


def quiz_prompt(topic, count=3, level="ninth grade"):
    """Ask for quiz questions with no answers."""
    if count < 1:
        raise ValueError("count has to be 1 or more")
    return f"Write {count} {level} quiz questions about {topic}. Number them. Do not give the answers."


if __name__ == "__main__":
    print(summary_prompt("  Penguins are birds. They cannot fly.  ", 1))
    print()
    print(label_prompt("My screen is cracked", ["hardware", "software"]))
    print()
    print(quiz_prompt("seabirds"))
