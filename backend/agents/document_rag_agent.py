import json
from backend.rag.ingest import get_vector_store, DB_DIR
import chromadb


def retrieve_document_evidence(claim, user_id=None):

    if user_id is not None and (
        type(user_id) is not int or user_id <= 0
    ):
        raise ValueError("Invalid user ID")

    collection_name = (
        "claimguard_evaluation"
        if user_id is None
        else f"claimguard_user_{user_id}"
    )

    empty_result = {
        "claim": claim,
        "total_sources": 0,
        "evidence": []
    }

    if not DB_DIR.exists():
        return empty_result

    client = chromadb.PersistentClient(path=str(DB_DIR))

    collections = {
        item if isinstance(item, str) else item.name
        for item in client.list_collections()
    }

    if collection_name not in collections:
        return empty_result

    if client.get_collection(collection_name).count() == 0:
        return empty_result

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
