from pathlib import Path
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from backend.rag.embeddings import get_embeddings
import hashlib

ROOT = Path(__file__).resolve().parents[2]

DOCUMENT_DIR = ROOT / "data" / "documents"
DB_DIR = ROOT / "data" / "chroma_db"


def get_vector_store(user_id=None):

    if user_id is None:
        collection = "claimguard_evaluation"
    else:
        if type(user_id) is not int or user_id <= 0:
            raise ValueError("Invalid user ID")

        collection = f"claimguard_user_{user_id}"


    return Chroma(
        collection_name=collection,
        persist_directory=str(DB_DIR),
        embedding_function=get_embeddings()
    )


def ingest_documents():
    raise RuntimeError(
        "Shared ingestion disabled. Upload documents using authenticated API."
    )


if __name__ == "__main__":
    ingest_documents()


def ingest_single_document(file_path, user_id):

    if type(user_id) is not int or user_id <= 0:
        raise ValueError("Invalid user ID")

    file = Path(file_path)

    if file.suffix.lower() == ".pdf":

        documents = PyPDFLoader(str(file)).load()

        for page in documents:
            page.metadata["source"] = file.name

    elif file.suffix.lower() == ".txt":

        documents = [
            Document(
                page_content=file.read_text(encoding="utf-8"),
                metadata={"source": file.name}
            )
        ]

    else:
        raise ValueError("Unsupported file type")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = [
        chunk for chunk in splitter.split_documents(documents)
        if chunk.page_content.strip()
    ]

    if not chunks:
        raise ValueError("No readable text found")

    unique_chunks = {}

    for chunk in chunks:
        chunk_id = hashlib.sha256(
            f"{chunk.metadata}:{chunk.page_content}".encode()
        ).hexdigest()

        unique_chunks[chunk_id] = chunk

    print("[RAG] Initializing vector store", flush=True)
    vector_store = get_vector_store(user_id)
    print("[RAG] Indexing document chunks", flush=True)

    vector_store.add_documents(
        list(unique_chunks.values()),
        ids=list(unique_chunks.keys())
    )

    print("[RAG] Document indexing complete", flush=True)

    return {
        "filename": file.name,
        "documents_loaded": len(documents),
        "chunks_created": len(unique_chunks)
    }
