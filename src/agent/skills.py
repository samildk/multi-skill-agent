import re

from langchain_core.tools import tool

from agent import prompts
from agent.calculator import calculate
from agent.schemas import Skill

_TEXT_PROMPTS = {
    Skill.SUMMARIZER: prompts.SUMMARIZER_PROMPT,
    Skill.TRANSLATOR: prompts.TRANSLATOR_PROMPT,
    Skill.GENERAL_CHAT: prompts.CHAT_PROMPT,
}


@tool("calculate")
def calculate_tool(expression: str) -> str:
    """Evaluate a math expression, e.g. '15/100*240000' or 'sqrt(16) + 2^3'."""
    return calculate(expression)


def _messages(system: str, request: str, previous: str | None):
    if previous is not None:
        request += f"\n\n<previous_result>\n{previous}\n</previous_result>"
    return [("system", system), ("human", request)]


def is_persian(text: str) -> bool:
    return bool(re.search(r"[آ-ی]", text))


def _calculation_failed(request: str) -> str:
    if is_persian(request):
        return "نتوانستم این محاسبه را انجام دهم."
    return "I could not perform that calculation."

def _run_calculator(request: str, previous: str | None, llm) -> str:
    caller = llm.bind_tools([calculate_tool], tool_choice="calculate")
    reply = caller.invoke(_messages(prompts.CALCULATOR_PROMPT, request, previous))
    lines = []
    for call in reply.tool_calls:
        try:
            result = calculate_tool.invoke(call["args"])
        except ValueError:  # bad arguments or CalculatorError
            return _calculation_failed(request)
        lines.append(f"{call['args']['expression']} = {result}")
    return "\n".join(lines) or _calculation_failed(request)


def run_skill(skill: Skill, request: str, llm, previous: str | None = None) -> str:
    if skill == Skill.CALCULATOR:
        return _run_calculator(request, previous, llm)
    reply = llm.invoke(_messages(_TEXT_PROMPTS[skill], request, previous))
    return reply.content.strip()