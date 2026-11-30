import pytest

from uuid import uuid4
from unittest.mock import patch

from backend.rag.ingest import get_vector_store
from backend.agents.document_rag_agent import retrieve_document_evidence
from backend.workflow.graph import (
    document_research_node,
    adaptive_research_node
)


@pytest.fixture(scope="module")
def rag_data():

    user1 = 900001
    user2 = 900002

    store1 = get_vector_store(user1)
    store2 = get_vector_store(user2)

    test_id = uuid4().hex
    text = f"Private ClaimGuard evidence {test_id}"

    store1.add_texts(
        texts=[text],
        ids=[test_id],
        metadatas=[{"source": "pytest_document.txt"}]
    )

    try:
        yield user1, user2, store1, store2, test_id, text
    finally:
        store1.delete(ids=[test_id])


def test_document_indexing(rag_data):

    _, _, store1, _, test_id, _ = rag_data

    assert test_id in store1.get(ids=[test_id])["ids"]


def test_document_retrieval(rag_data):

    user1, _, _, _, _, text = rag_data

    result = retrieve_document_evidence(text, user1)

    assert any(
        e["content"] == text
        for e in result["evidence"]
    )


def test_document_isolation(rag_data):

    _, user2, _, store2, test_id, text = rag_data

    assert test_id not in store2.get(ids=[test_id])["ids"]

    result = retrieve_document_evidence(text, user2)

    assert not any(
        e["content"] == text
        for e in result["evidence"]
    )


def contains_evidence(result, text):

    return any(
        e["content"] == text
        for record in result["document_results"]["research_results"]
        for e in record["evidence"]
    )


def test_langgraph_retrieval(rag_data):

    user1, user2, _, _, _, text = rag_data

    for uid in [user1, user2]:

        result = document_research_node({
            "user_id": uid,
            "research_plan": {
                "tasks": [{"claim": text}]
            }
        })

        assert contains_evidence(result, text) == (uid == user1)


def test_adaptive_research_isolation(rag_data):

    user1, user2, _, _, _, text = rag_data

    with patch(
        "backend.workflow.graph.conduct_web_research",
        return_value={"research_results": []}
    ):

        for uid in [user1, user2]:

            result = adaptive_research_node({
                "user_id": uid,
                "research_plan": {
                    "tasks": [{"claim": text}]
                },
                "web_results": {"research_results": []},
                "document_results": {"research_results": []}
            })

            assert contains_evidence(result, text) == (uid == user1)
