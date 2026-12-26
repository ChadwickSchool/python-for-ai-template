# test_conversation.py
from conversation import Conversation
from fakes import FakeClient, says, wants


def double(n):
    return n * 2


def test_a_plain_answer():
    chat = Conversation(FakeClient(says("Hello.")), "fake", "")
    assert chat.ask("Hi").answer == "Hello."


def test_it_remembers():
    client = FakeClient(says("Hi, Sam."), says("Sam."))
    chat = Conversation(client, "fake", "")
    chat.ask("I am Sam.")
    chat.ask("Who am I?")
    assert client.sent[1][0]["content"] == "I am Sam."


def test_a_tool_result_goes_back():
    client = FakeClient(wants("double", '{"n": 21}'), says("42"))
    turn = Conversation(client, "fake", "", {"double": double}).ask("Double 21")
    assert turn.calls == ['double {"n": 21}']
    assert client.sent[1][-1]["output"] == "42"


def test_a_broken_tool_does_not_crash():
    client = FakeClient(wants("double", '{"x": 1}'), says("Sorry."))
    Conversation(client, "fake", "", {"double": double}).ask("Double 21")
    assert client.sent[1][-1]["output"].startswith("ERROR TypeError")


def test_it_stops_at_the_limit():
    client = FakeClient(*[wants("double", '{"n": 1}')] * 3)
    turn = Conversation(client, "fake", "", {"double": double}, limit=3).ask("Loop")
    assert turn.answer == "I ran out of steps."
    assert len(client.sent) == 3
