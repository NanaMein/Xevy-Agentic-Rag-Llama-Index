from llama_index.core import SimpleDirectoryReader, Document
from pathlib import Path


DATA_SOURCES: list[Document] | None = None

def get_local_documents(path: str = "data_sources", ) -> list[Document]:
    global DATA_SOURCES
    if DATA_SOURCES:
        return DATA_SOURCES

    try:
        input_dir = str(Path(path))
        DATA_SOURCES = SimpleDirectoryReader(
            input_dir=input_dir,
            recursive=True
        ).load_data()
        return DATA_SOURCES
    except Exception as e:
        print(f"Error occurred while loading local documents: {e}")
        raise