from langchain_huggingface import HuggingFaceEmbeddings
from functools import lru_cache


@lru_cache(maxsize=1)
def get_embeddings():

    print("[RAG] Loading embedding model...", flush=True)

    model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"batch_size": 4}
    )

    print("[RAG] Embedding model ready", flush=True)

    return model


if __name__ == "__main__":

    embeddings = get_embeddings()

    vector = embeddings.embed_query(
        "The Earth revolves around the Sun."
    )

    print("Embedding generated successfully!")
    print("Vector dimension:", len(vector))
