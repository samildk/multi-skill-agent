from langchain_core.exceptions import OutputParserException

from agent.router import route
from agent.schemas import RouteDecision, Skill


class FakeLLM:
    def __init__(self, *replies):
        self.replies = list(replies)

    def invoke(self, messages):
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply


def test_retries_after_bad_output():
    good = RouteDecision(skills=["calculator"])
    assert route("2+2", FakeLLM(OutputParserException("bad"), good)) == good


def test_falls_back_to_chat_after_two_failures():
    decision = route("hi", FakeLLM(None, None))
    assert decision.skills == [Skill.GENERAL_CHAT]