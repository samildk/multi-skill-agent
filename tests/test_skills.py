from langchain_core.messages import AIMessage

from agent.schemas import Skill
from agent.skills import run_skill


class FakeLLM:
    def __init__(self, reply):
        self.reply = reply
        self.messages = None

    def bind_tools(self, tools, **kwargs):
        return self

    def invoke(self, messages):
        self.messages = messages
        return self.reply


def tool_reply(expression):
    call = {"name": "calculate", "args": {"expression": expression}, "id": "1"}
    return AIMessage(content="", tool_calls=[call])


def test_calculator_uses_the_tool():
    llm = FakeLLM(tool_reply("25*17"))
    assert run_skill(Skill.CALCULATOR, "What is 25*17?", llm) == "25*17 = 425"


def test_calculator_error_is_answered_in_persian():
    llm = FakeLLM(tool_reply("1/0"))
    assert run_skill(Skill.CALCULATOR, "۱ تقسیم بر ۰", llm).startswith("نتوانستم")


def test_second_skill_receives_previous_result():
    llm = FakeLLM(AIMessage(content="ok"))
    run_skill(Skill.TRANSLATOR, "translate it", llm, previous="the summary")
    assert "the summary" in llm.messages[1][1]