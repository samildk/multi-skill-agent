from enum import StrEnum

from pydantic import BaseModel, Field, model_validator


class Skill(StrEnum):
    SUMMARIZER = "summarizer"
    TRANSLATOR = "translator"
    CALCULATOR = "calculator"
    GENERAL_CHAT = "general_chat"


class RouteDecision(BaseModel):
    """The router's decision about how to handle a user prompt."""

    skills: list[Skill] = Field(
        default_factory=list,
        max_length=2,
        description="Skills to run, in execution order.",
    )
    chained: bool = Field(
        default=False,
        description="True if the second skill needs the first skill's output.",
    )
    needs_clarification: bool = Field(
        default=False,
        description="True if it is unclear what the user wants.",
    )

    @model_validator(mode="after")
    def check_consistency(self):
        if self.needs_clarification:
            self.skills = []
        elif not self.skills:
            raise ValueError("choose at least one skill or ask for clarification")

        if len(set(self.skills)) != len(self.skills):
            raise ValueError("skills must not repeat")

        if len(self.skills) < 2:
            self.chained = False
        return self