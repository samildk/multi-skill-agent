import sys

from openai import APIError

from agent.graph import build_graph
from agent.llm import get_llm
from agent.router import build_router_llm


def ask(graph, request: str) -> None:
    try:
        state = graph.invoke({"request": request})
    except APIError as error:
        print(f"The model service failed, please try again. ({type(error).__name__})")
        return
    skills = ", ".join(skill.value for skill in state["decision"].skills)
    print(f"[skills: {skills or 'clarification'}]")
    print(state["answer"])


def main() -> None:
    graph = build_graph(get_llm(), build_router_llm())
    if len(sys.argv) > 1:
        ask(graph, " ".join(sys.argv[1:]))
        return
    print("Type a request, or 'exit' to quit.")
    while True:
        try:
            request = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if request == "exit":
            break
        if request:
            ask(graph, request)


if __name__ == "__main__":
    main()