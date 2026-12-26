# test_prompts.py
import pytest

from prompts import label_prompt, quiz_prompt, summary_prompt


def test_summary_trims_the_text():
    assert "---\nHello.\n---" in summary_prompt("  Hello.  \n")


def test_one_sentence_is_singular():
    assert "in 1 sentence." in summary_prompt("Hello.", 1)


def test_every_label_is_in_the_prompt():
    prompt = label_prompt("My screen is cracked", ["hardware", "software"])
    assert "hardware, software" in prompt
    assert prompt.endswith("Label:")


def test_quiz_uses_its_defaults():
    prompt = quiz_prompt("seabirds")
    assert "3 ninth grade" in prompt


def test_zero_questions_is_an_error():
    with pytest.raises(ValueError):
        quiz_prompt("seabirds", 0)
