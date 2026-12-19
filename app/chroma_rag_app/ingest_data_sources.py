from llama_index.core import VectorStoreIndex, StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
from .embeddings import azure_embedding_model as embed_model
from .llm_models import azure_llm as llm
from .data_sources_extration import get_local_documents
import chromadb

CHROMA_DB_FILE_PATH = "./chroma_db"
COLLECTION_NAME = "docs_collection"
STORAGE_CONTEXT_DIR = "./storage"

docs_collected = get_local_documents()

def get_chroma_collection(persist_data: bool = False):
    if persist_data:
        client = chromadb.PersistentClient(path=CHROMA_DB_FILE_PATH)
    else:
        client = chromadb.EphemeralClient()

    return client.get_or_create_collection(COLLECTION_NAME)

chroma_collection = get_chroma_collection()

vector_store = ChromaVectorStore(chroma_collection=chroma_collection)


storage_context = StorageContext.from_defaults(
    persist_dir=STORAGE_CONTEXT_DIR,
    vector_store=vector_store
)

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