import json
from backend.rag.ingest import get_vector_store


def retrieve_document_evidence(claim, user_id=None):

    vector_store = get_vector_store(user_id)

    results = vector_store.similarity_search_with_score(
        claim,
        k=3
    )

    evidence = []

    for document, distance in results:

        evidence.append({
            "title": document.metadata.get(
                "source", "Unknown"
            ),
            "content": document.page_content,
            "page": document.metadata.get("page"),
            "distance": float(distance),
            "source_type": "document"
        })

    return {
        "claim": claim,
        "total_sources": len(evidence),
        "evidence": evidence
    }


def conduct_document_research(research_plan, user_id=None):

    results = [
        retrieve_document_evidence(task["claim"], user_id)
        for task in research_plan.get("tasks", [])
    ]

    return {
        "total_claims": len(results),
        "total_sources": sum(
            result["total_sources"] for result in results
        ),
        "research_results": results
    }


if __name__ == "__main__":

    result = retrieve_document_evidence(
        "The Earth is flat."
    )

    print(json.dumps(result, indent=4))
