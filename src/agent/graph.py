from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from agent.router import route
from agent.schemas import RouteDecision, Skill
from agent.skills import is_persian, run_skill


class AgentState(TypedDict, total=False):
    request: str
    decision: RouteDecision
    results: list[str]
    answer: str


def _next_node(state: AgentState) -> str:
    decision = state["decision"]
    if decision.needs_clarification:
        return "clarify"
    done = len(state["results"])
    if done < len(decision.skills):
        return decision.skills[done].value
    return "combine"


def _clarify(state: AgentState):
    if is_persian(state["request"]):
        return {"answer": "دقیقاً چه کاری انجام دهم؟ خلاصه‌سازی، ترجمه، محاسبه یا گفتگو؟"}
    return {"answer": "What would you like me to do: summarize, translate, calculate or chat?"}


def _combine(state: AgentState):
    results = state["results"]
    return {"answer": results[-1] if state["decision"].chained else "\n\n".join(results)}


def build_graph(llm, router_llm):
    def router(state: AgentState):
        return {"decision": route(state["request"], router_llm), "results": []}

    def skill_node(skill: Skill):
        def node(state: AgentState):
            results = state["results"]
            previous = results[-1] if results and state["decision"].chained else None
            output = run_skill(skill, state["request"], llm, previous)
            return {"results": results + [output]}

        return node

    graph = StateGraph(AgentState)
    graph.add_node("router", router)
    graph.add_node("clarify", _clarify)
    graph.add_node("combine", _combine)
    graph.add_edge(START, "router")

    targets = [skill.value for skill in Skill] + ["combine"]
    graph.add_conditional_edges("router", _next_node, targets + ["clarify"])
    for skill in Skill:
        graph.add_node(skill.value, skill_node(skill))
        graph.add_conditional_edges(skill.value, _next_node, targets)

    graph.add_edge("clarify", END)
    graph.add_edge("combine", END)
    return graph.compile()