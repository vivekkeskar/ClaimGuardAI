from langchain_huggingface import HuggingFaceEmbeddings
from functools import lru_cache


@lru_cache(maxsize=1)
def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


if __name__ == "__main__":

    embeddings = get_embeddings()

    vector = embeddings.embed_query(
        "The Earth revolves around the Sun."
    )

    print("Embedding generated successfully!")
    print("Vector dimension:", len(vector))
