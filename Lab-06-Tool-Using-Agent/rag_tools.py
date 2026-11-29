import os
from pathlib import Path

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.tools import tool

BASE = Path(__file__).resolve().parent

VECTOR_DIR = Path(
    os.getenv(
        "LAB05_VECTOR_DIR",
        str(
            BASE.parent
            / "Lab-05-RAG-Architecture"
            / "vector_store"
        )
    )
)

COLLECTION = os.getenv(
    "LAB05_COLLECTION",
    "university_handbook_v1"
)


@tool
def search_university_knowledge(query: str) -> str:
    """Retrieve academic information from the Lab 05 handbook."""

    if not (VECTOR_DIR / "chroma.sqlite3").is_file():

        return (
            f"Vector store not found at {VECTOR_DIR}. "
            "Run Lab 05 ingest.py first."
        )

    store = Chroma(
        collection_name=COLLECTION,
        persist_directory=str(VECTOR_DIR),
        embedding_function=OllamaEmbeddings(
            model="qwen3-embedding:0.6b",
            base_url="http://localhost:11434"
        ),
        create_collection_if_not_exists=False
    )

    docs = store.similarity_search(
        query,
        k=5
    )

    return "\n\n".join(
        f"[Source {i}] "
        f"{doc.metadata.get('filename', 'Unknown PDF')} "
        f"- Page {int(doc.metadata.get('page', 0)) + 1}\n"
        f"{doc.page_content}"

        for i, doc in enumerate(docs, 1)

    ) or "No matching indexed documents."