import json

from langgraph.graph import StateGraph, START, END

from backend.workflow.state import ClaimGuardState

from backend.agents.claim_extraction_agent import extract_claims
from backend.agents.research_planner_agent import create_research_plan
from backend.agents.web_research_agent import conduct_web_research
from backend.agents.document_rag_agent import conduct_document_research
from backend.agents.evidence_verification_agent import conduct_evidence_verification
from backend.agents.source_credibility_agent import evaluate_source_credibility
from backend.agents.verdict_agent import generate_final_verdicts


def extraction_node(state):

    print("Agent 1: Extracting claims...")

    return {
        "extracted_claims": extract_claims(state["claim"])
    }


def planner_node(state):

    print("Agent 2: Planning research...")

    return {
        "research_plan": create_research_plan(
            state["extracted_claims"]
        )
    }


def web_research_node(state):

    print("Agent 3: Searching web...")

    return {
        "web_results": conduct_web_research(
            state["research_plan"]
        )
    }


def document_research_node(state):

    print("Agent 4: Retrieving documents...")

    return {
        "document_results": conduct_document_research(
            state["research_plan"],
            state.get("user_id")
        )
    }


def verification_node(state):

    print("Agent 5: Verifying evidence...")

    return {
        "verification_results": conduct_evidence_verification(
            state["web_results"],
            state["document_results"]
        )
    }


def credibility_node(state):

    print("Agent 6: Assessing source credibility...")

    return {
        "credibility_results": evaluate_source_credibility(
            state["verification_results"]
        )
    }


def verdict_node(state):

    print("Agent 7: Generating verdict...")

    return {
        "final_verdicts": generate_final_verdicts(
            state["credibility_results"]
        ),
        "research_attempts": state.get(
            "research_attempts", 0
        ) + 1
    }


def unverified_node(state):

    return {
        "final_verdicts": {
            "total_claims": 1,
            "verdicts": [
                {
                    "claim": state["claim"],
                    "verdict": "UNVERIFIED",
                    "explanation": "No verifiable factual claim identified.",
                    "citations": [],
                    "needs_more_research": False
                }
            ],
            "needs_more_research": False
        }
    }


def check_verifiable(state):

    extracted = state["extracted_claims"]

    if (
        extracted.get("is_verifiable")
        and extracted.get("sub_claims")
    ):
        return "planner"

    return "unverified"


workflow = StateGraph(ClaimGuardState)

workflow.add_node("extraction", extraction_node)
workflow.add_node("planner", planner_node)
workflow.add_node("web_research", web_research_node)
workflow.add_node("document_research", document_research_node)
workflow.add_node("verification", verification_node)
workflow.add_node("credibility", credibility_node)
workflow.add_node("verdict", verdict_node)
workflow.add_node("unverified", unverified_node)

workflow.add_edge(START, "extraction")

workflow.add_conditional_edges(
    "extraction",
    check_verifiable,
    {
        "planner": "planner",
        "unverified": "unverified"
    }
)

workflow.add_edge("planner", "web_research")
workflow.add_edge("planner", "document_research")

workflow.add_edge(
    ["web_research", "document_research"],
    "verification"
)

workflow.add_edge("verification", "credibility")
workflow.add_edge("credibility", "verdict")

def reresearch_node(state):

    print("Agentic RAG: Refining research queries...")

    from backend.agents.reresearch_agent import create_refined_plan

    refined_plan = create_refined_plan(
        state["research_plan"],
        state["final_verdicts"]
    )

    return {"research_plan": refined_plan}


def adaptive_research_node(state):

    from copy import deepcopy

    plan = state["research_plan"]

    new_web = conduct_web_research(plan)
    new_docs = conduct_document_research(plan, state.get("user_id"))

    def merge_results(old, new):

        combined = deepcopy(old)

        records = {
            item["claim"]: item
            for item in combined.get("research_results", [])
        }

        for item in new.get("research_results", []):

            claim = item["claim"]

            target = records.setdefault(
                claim,
                {"claim": claim, "evidence": []}
            )

            existing = {
                (
                    e.get("url"),
                    e.get("title"),
                    e.get("content")
                )
                for e in target["evidence"]
            }

            for evidence in item.get("evidence", []):

                key = (
                    evidence.get("url"),
                    evidence.get("title"),
                    evidence.get("content")
                )

                if key not in existing:
                    target["evidence"].append(evidence)
                    existing.add(key)

            target["total_sources"] = len(target["evidence"])

        results = list(records.values())

        return {
            "total_claims": len(results),
            "total_sources": sum(
                len(item["evidence"]) for item in results
            ),
            "research_results": results
        }

    return {
        "web_results": merge_results(
            state["web_results"], new_web
        ),
        "document_results": merge_results(
            state["document_results"], new_docs
        )
    }


def check_research_required(state):

    attempts = state.get("research_attempts", 0)
    maximum = state.get("max_research_attempts", 2)

    if (
        state["final_verdicts"].get("needs_more_research")
        and attempts < maximum
    ):
        return "reresearch"

    return "finish"


def check_refined_plan(state):

    if state["research_plan"].get("tasks"):
        return "adaptive_research"

    return "finish"


workflow.add_node("reresearch", reresearch_node)

workflow.add_node(
    "adaptive_research",
    adaptive_research_node
)

workflow.add_conditional_edges(
    "verdict",
    check_research_required,
    {
        "reresearch": "reresearch",
        "finish": END
    }
)

workflow.add_conditional_edges(
    "reresearch",
    check_refined_plan,
    {
        "adaptive_research": "adaptive_research",
        "finish": END
    }
)

workflow.add_edge("adaptive_research", "verification")

workflow.add_edge("unverified", END)

claim_guard_graph = workflow.compile()


def verify_claim(claim, user_id=None):

    result = claim_guard_graph.invoke({
        "claim": claim,
        "user_id": user_id,
        "research_attempts": 0,
        "max_research_attempts": 2
    })

    return result


if __name__ == "__main__":

    result = verify_claim("The Earth is flat.")

    print("\n===== FINAL VERDICT =====")

    print(json.dumps(
        result["final_verdicts"],
        indent=4
    ))
