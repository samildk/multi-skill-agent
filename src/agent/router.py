from langchain_core.exceptions import OutputParserException
from pydantic import ValidationError

from agent.llm import get_llm
from agent.prompts import ROUTER_PROMPT
from agent.schemas import RouteDecision, Skill


def build_router_llm():
    return get_llm().with_structured_output(RouteDecision, method="function_calling")


def route(user_prompt: str, router_llm) -> RouteDecision:
    messages = [("system", ROUTER_PROMPT), ("human", user_prompt)]
    for _ in range(2):  # first try and one retry
        try:
            decision = router_llm.invoke(messages)
        except (ValidationError, OutputParserException):
            continue
        if decision is not None:
            return decision
    return RouteDecision(skills=[Skill.GENERAL_CHAT])