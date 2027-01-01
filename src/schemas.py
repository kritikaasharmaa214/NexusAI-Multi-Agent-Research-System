from pydantic import BaseModel, Field


class ResearchPlan(BaseModel):

    objective: str
    subtasks: list[str]
    search_queries: list[str]


class EvaluationResult(BaseModel):

    score: int = Field(ge=0, le=100)

    approved: bool

    issues: list[str]

    improvements: list[str]


class GroundingEvaluation(BaseModel):

    grounding_score: int = Field(ge=0, le=100)

    supported_claims: list[str]

    unsupported_claims: list[str]

    partially_supported_claims: list[str]

    recommendations: list[str]
