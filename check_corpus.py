# check_corpus.py
# Checks that a text file will work as your corpus for the rest of the course.
#
#     uv run check_corpus.py data/your-file.txt
import os
import sys

if len(sys.argv) != 2:
    sys.exit("Give the name of one file: uv run check_corpus.py data/your-file.txt")
path = sys.argv[1]
if not os.path.exists(path):
    sys.exit(f"No file named {path}")

problems = []
try:
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
except UnicodeDecodeError:
    sys.exit("NOT READY: this is not a plain text file in UTF-8. In VS Code, open it and use Save with Encoding, UTF-8.")

words = text.split()
paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
long_enough = [p for p in paragraphs if len(p.split()) >= 15]
different = set(long_enough)
odd = sum(1 for letter in text if letter == "\ufffd" or (ord(letter) < 32 and letter not in "\n\t\r"))
tags = text.count("</") + text.count("{{") + text.count("[edit]")

print(f"{len(words):,} words")
print(f"{len(long_enough)} paragraphs of 15 words or more")
if long_enough:
    print(f"longest paragraph: {max(len(p.split()) for p in long_enough)} words")

if len(words) < 2000:
    problems.append("It is shorter than 2,000 words. Add more text about the same thing.")
if len(words) > 100000:
    problems.append("It is longer than 100,000 words. Keep one part of it.")
if len(long_enough) < 30:
    problems.append("It has fewer than 30 paragraphs of 15 words or more. Put a blank line between paragraphs.")
if long_enough and max(len(p.split()) for p in long_enough) > 600:
    problems.append("One paragraph is longer than 600 words. Break it up with blank lines.")
if len(long_enough) - len(different) > 5:
    problems.append(f"{len(long_enough) - len(different)} paragraphs are copies of others. Delete the copies.")
if odd > 0:
    problems.append(f"{odd} characters did not survive the copy. Look for boxes and question marks.")
if tags > 5:
    problems.append("It still has pieces of a web page in it, such as </p> or [edit]. Delete them.")

print()
if problems:
    print("NOT READY")
    for problem in problems:
        print("-", problem)
else:
    print("READY")
