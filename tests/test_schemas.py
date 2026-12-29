import pytest
from pydantic import ValidationError

from agent.schemas import RouteDecision, Skill


def test_two_skills_keep_their_order():
    decision = RouteDecision(skills=["summarizer", "translator"], chained=True)
    assert decision.skills == [Skill.SUMMARIZER, Skill.TRANSLATOR]
    assert decision.chained


@pytest.mark.parametrize(
    "skills",
    [
        ["summarizer", "translator", "calculator"],
        ["translator", "translator"],
        ["poet"],
        [],
    ],
)
def test_invalid_skills_are_rejected(skills):
    with pytest.raises(ValidationError):
        RouteDecision(skills=skills)


def test_single_skill_is_never_chained():
    assert not RouteDecision(skills=["calculator"], chained=True).chained


def test_clarification_drops_skills():
    decision = RouteDecision(skills=["translator"], needs_clarification=True)
    assert decision.skills == []