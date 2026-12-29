from langchain_core.messages import AIMessage

from agent.graph import build_graph
from agent.schemas import RouteDecision


class FakeLLM:
    def __init__(self, *replies):
        self.replies = list(replies)
        self.calls = []

    def invoke(self, messages):
        self.calls.append(messages)
        return self.replies.pop(0)


def run(decision, *replies):
    llm = FakeLLM(*[AIMessage(content=reply) for reply in replies])
    state = build_graph(llm, FakeLLM(decision)).invoke({"request": "do it"})
    return state["answer"], llm.calls


def test_chained_skills_pass_the_result_on():
    decision = RouteDecision(skills=["summarizer", "translator"], chained=True)
    answer, calls = run(decision, "summary", "translation")
    assert answer == "translation"
    assert "summary" in calls[1][1][1]


def test_independent_skills_are_joined():
    decision = RouteDecision(skills=["general_chat", "translator"])
    answer, _ = run(decision, "hello", "سلام")
    assert answer == "hello\n\nسلام"


def test_clarification_runs_no_skill():
    answer, calls = run(RouteDecision(needs_clarification=True))
    assert "What would you like" in answer
    assert calls == []