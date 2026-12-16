from llama_index.core import SimpleDirectoryReader, Document
from llama_index.core import VectorStoreIndex
from pathlib import Path

DATA_SOURCES: list[Document] | None = None

def load_local_documents(path: str = "data_sources", ) -> list[Document]:
    global DATA_SOURCES
    if DATA_SOURCES:
        return DATA_SOURCES
    
    input_dir = str(Path(path))
    DATA_SOURCES = SimpleDirectoryReader(
        input_dir=input_dir,
        recursive=True
    ).load_data()
    return DATA_SOURCES


docs_collected = load_local_documents()
index = VectorStoreIndex.from_documents(docs_collected)
index.as_query_engine()