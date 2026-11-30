from pydantic import BaseModel, Field


class ClaimRequest(BaseModel):

    claim: str = Field(
        min_length=3,
        max_length=5000,
        description="Factual claim to verify"
    )


class EvaluationRequest(BaseModel):

    limit: int = Field(
        default=2,
        ge=1,
        le=5
    )
