from llama_index.core import Document, VectorStoreIndex, StorageContext
from llama_index.core.query_engine import BaseQueryEngine
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from .data_sources_extration import get_local_documents
import chromadb

CHROMA_DB_FILE_PATH = "./chroma_db"
CHROMA_VECTOR_STORE: ChromaVectorStore | None = None
CHROMA_INDEX: VectorStoreIndex | None = None


class ChromaRagWorkflow:
    def __init__(
            self, 
            embed_model: OpenAIEmbedding, 
            llm: OpenAI, 
            persist_vector_data: bool = False
        ):
        self.embed_model = embed_model
        self.llm = llm
        self.persist_data = persist_vector_data

    def _get_chroma_client(self):
        if self.persist_data:
            client = chromadb.PersistentClient(path=CHROMA_DB_FILE_PATH)
        else:
            client = chromadb.EphemeralClient()
        return client

    def _get_chroma_collection(self):
        client = self._get_chroma_client()
        return client.get_or_create_collection("docs_collection")

    def _get_vector_store(self):
        collection = self._get_chroma_collection()
        return ChromaVectorStore(chroma_collection=collection)

    @property
    def vector_store(self) -> ChromaVectorStore:
        global CHROMA_VECTOR_STORE
        if CHROMA_VECTOR_STORE is None:
            CHROMA_VECTOR_STORE = self._get_vector_store()
        return CHROMA_VECTOR_STORE


    def create_index_to_ingest_documents(self, docs: list) -> VectorStoreIndex:
        if not docs:
            raise ValueError("No documents provided for ingestion.")
        
        for doc in docs:
            if not isinstance(doc, Document):
                raise ValueError("All items in docs must be instances of Document.")
        
        storage_context = StorageContext.from_defaults(
            vector_store=self.vector_store
        )
        index = VectorStoreIndex.from_documents(
            docs, 
            embed_model=self.embed_model,
            storage_context=storage_context
        )
        return index

    def create_index_to_retrieve_documents(self) -> VectorStoreIndex:
        global CHROMA_INDEX
        if CHROMA_INDEX is None:
            CHROMA_INDEX = VectorStoreIndex.from_vector_store(
                vector_store=self.vector_store,
                embed_model=self.embed_model
            )
        return CHROMA_INDEX

    def get_query_engine_by_index(self, index: VectorStoreIndex) -> BaseQueryEngine:
        if not isinstance(index, VectorStoreIndex):
            raise ValueError("Provided index must be an instance of VectorStoreIndex.")
        
        query_engine = index.as_query_engine(
            llm=self.llm, 
            similarity_top_k=3
        )
        return query_engine

    def chat_engine(self, query: str, query_engine: BaseQueryEngine):
        return query_engine.query(query)


def chat_chroma_db(query: str, llm, embed):
    workflow = ChromaRagWorkflow(llm=llm, embed_model=embed, persist_vector_data=True)
    index = workflow.create_index_to_retrieve_documents()
    query_engine = workflow.get_query_engine_by_index(index=index)
    chat = workflow.chat_engine(query=query, query_engine=query_engine)
    return chat

# try:
#     from .llm_models import azure_llm
#     from .embeddings import azure_embedding_model
#     docs = get_local_documents()
#     ChromaRagWorkflow(
#         llm=azure_llm,
#         embed_model=azure_embedding_model,
#         persist_vector_data=True
#     ).create_index_to_ingest_documents(docs=docs)
#     print("Success!")
# except Exception as ex:
#     print(f"Fuck failure: {ex!s}")
#     raise