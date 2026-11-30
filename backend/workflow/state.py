from typing import TypedDict


class ClaimGuardState(TypedDict, total=False):

    claim: str

    user_id: int | None

    extracted_claims: dict

    research_plan: dict

    web_results: dict

    document_results: dict

    verification_results: dict

    credibility_results: dict

    final_verdicts: dict

    research_attempts: int

    max_research_attempts: int
