from llama_index.core import VectorStoreIndex, StorageContext
from .embeddings import azure_embedding_model as embed_model
from .llm_models import azure_llm as llm
from .data_sources_extration import get_local_documents


docs_collected = get_local_documents()

storage_context = StorageContext.from_defaults(persist_dir="./storage")

index = VectorStoreIndex.from_documents(
    docs_collected, 
    embed_model=embed_model,
    storage_context=storage_context
)

query_engine = index.as_query_engine(
    llm=llm, 
    similarity_top_k=3
)


def ask_query(query:str):
    response = query_engine.query(query)
    return response.response