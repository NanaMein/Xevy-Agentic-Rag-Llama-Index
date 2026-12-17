from llama_index.core import SimpleDirectoryReader, Document
from llama_index.core import VectorStoreIndex
from llama_index.llms.openai import OpenAI
from app.core.config import settings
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

llm = OpenAI(
    model="gpt-6-luna",
    api_base=settings.azure_openai_endpoint,
    api_key=settings.azure_api_key,
)
# docs_collected = load_local_documents()
# index = VectorStoreIndex.from_documents(docs_collected)
# query_engine = index.as_query_engine()

response = llm.complete("What is the capital of France?")
print("Response from Azure OpenAI:", response.text)
