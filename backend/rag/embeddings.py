from functools import lru_cache
from langchain_core.embeddings import Embeddings
from chromadb.utils.embedding_functions import ONNXMiniLM_L6_V2


class ONNXEmbeddings(Embeddings):

    def __init__(self):
        self.model = ONNXMiniLM_L6_V2(
            preferred_providers=["CPUExecutionProvider"]
        )

    def embed_documents(self, texts):
        vectors = self.model(texts)
        return [vector.tolist() for vector in vectors]

    def embed_query(self, text):
        return self.embed_documents([text])[0]


@lru_cache(maxsize=1)
def get_embeddings():

    print("[RAG] Loading ONNX embedding engine", flush=True)

    model = ONNXEmbeddings()

    print("[RAG] ONNX engine initialized", flush=True)

    return model


if __name__ == "__main__":

    embeddings = get_embeddings()

    vector = embeddings.embed_query(
        "The Earth revolves around the Sun."
    )

    assert len(vector) == 384

    print("Embedding generated successfully!")
    print("Vector dimension:", len(vector))
