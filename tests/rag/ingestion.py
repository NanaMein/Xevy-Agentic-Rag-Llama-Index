from llama_index.core.schema import MetadataMode
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import VectorStoreIndex, Document
from app.chroma_rag_app.data_sources_extration import get_local_documents
from app.chroma_rag_app.embeddings import azure_embedding_model
from app.chroma_rag_app.llm_models import azure_llm



def line_cut():
    print("*---" * 50 , "\n")

def line_cut_x():
    print("X--x--" * 50 , "\n")

FIRST_QUESTION: str = "what is the full file path?"
SECOND_QUESTION: str = "what is/are the file name/s?"
THIRD_QUERY: str = "please show me the dates and the file size"

DATA_SOURCES = get_local_documents("tests/data_sources/")

SENTENCE_SPLITTER = SentenceSplitter(chunk_size=512, chunk_overlap=50)

def _get_sanitize_data_sources(data_sources, purge_metadata: bool = False):
    new_data_sources = []
    for data in data_sources:
        if purge_metadata:
            data.metadata = {}
        else:
            data.metadata.pop("file_path", None)
            data.metadata["file_name"] = "Happy-go-lucky.txt"
        new_data_sources.append(data)
        
    return new_data_sources

def _get_nodes_from_data_sources(data_sources):
    return SENTENCE_SPLITTER.get_nodes_from_documents(documents=data_sources)

def _get_index_from_nodes(nodes):
    return VectorStoreIndex(nodes=nodes, embed_model=embed)

def _get_response_from_index(index: VectorStoreIndex, query: str = SECOND_QUESTION):
    _query_engine = index.as_query_engine(llm=llm)
    _response = _query_engine.query(query)
    return _response.response

def test_document_ingestion(is_sanitized: bool, documents: list | None = None, purge_metadata: bool = False):
    if is_sanitized:    
        new_docs = _get_sanitize_data_sources(documents, purge_metadata)
    else:
        new_docs = documents
    nodes = _get_nodes_from_data_sources(new_docs)
    index = _get_index_from_nodes(nodes)
    response = _get_response_from_index(index)
    line_cut()
    print(response)
    line_cut_x()
    print(f"\n\n***{nodes}***")

# test_document_ingestion(False, DATA_SOURCES, True)
# print(_get_sanitize_data_sources(DATA_SOURCES, True))

QUESTION_CHOICES = [
    "what is the full file path?",
    "what is/are the file name/s?",
    "please show me the dates and the file size"
]

class TestDocumentIngestion:
    def __init__(self, purge_metadata: bool, is_sanitize: bool, llm, embed, question_choice: int = 1):
        self.llm = llm
        self.embed = embed
        
        self.question = question_choice - 1
        self.purge_metadata = purge_metadata
        self.is_sanitize = is_sanitize
        self._data_sources = None
        self._sentence_splitter = None
        print("TestDocumentIngestion class is initializing... ")

    @property
    def data_sources(self):
        if self._data_sources is None:
            local_documents = get_local_documents("tests/data_sources")

            if self.is_sanitize:
                self._data_sources = self._sanitize_documents(docs=local_documents)
            
            else:
                self._data_sources = local_documents
        
        return self._data_sources

    @property
    def parser(self):
        if self._sentence_splitter is None:
            self._sentence_splitter = SentenceSplitter(chunk_size=512, chunk_overlap=50)
        return self._sentence_splitter

    def _sanitize_documents(self, docs):
        filtered_docs = []
        for doc in docs:
            if self.purge_metadata:
                doc.metadata = {}
            else:
                doc.metadata["file_name"] = "Happy-go-lucky.txt"
                doc.metadata.pop("file_path", None)

            filtered_docs.append(doc)
        return filtered_docs

    def test_get_response(self):

        nodes = self.parser.get_nodes_from_documents(
            documents=self.data_sources
        )

        index = VectorStoreIndex(
            nodes=nodes, embed_model=self.embed,
        )

        query_engine = index.as_query_engine(llm=self.llm)

        raw_resp = query_engine.query(self.question)

        return raw_resp.response

    def test_show_response_process(self):
        print("START OF THE TEST PROCESS")
        print("*———" * 50)
        nodes = self._get_nodes_from_docs()

        resp = self.test_get_response()
        # print(nodes)
        print("*———" * 50)
        print(f"Question: {self.question}")
        print(f"Answer: {resp}")
        print("*———" * 50)
        for n in nodes:
            print(n.get_content(metadata_mode=MetadataMode.ALL))
        print("END OF THE PROCESS \n\n")

        
first_test = TestDocumentIngestion(
    purge_metadata=False,
    is_sanitize=False,
    llm=azure_llm,
    embed=azure_embedding_model,
    question_choice=3
).test_show_response_process()

TestDocumentIngestion(
    purge_metadata=True,
    is_sanitize=False,
    llm=azure_llm, embed=azure_embedding_model,
    question_choice=3
).test_show_response_process()
    
TestDocumentIngestion(
    purge_metadata=False,
    is_sanitize=True,
    llm=azure_llm, embed=azure_embedding_model,
    question_choice=3
).test_show_response_process()

TestDocumentIngestion(
    purge_metadata=True,
    is_sanitize=True,
    llm=azure_llm, embed=azure_embedding_model,
    question_choice=3
).test_show_response_process()


# https://developers.llamaindex.ai/python/framework/module_guides/loading/documents_and_nodes/usage_documents/
# 
# from llama_index.core import Document
# from llama_index.core.schema import MetadataMode

# document = Document(
#     text="This is a super-customized document",
#     metadata={
#         "file_name": "super_secret_document.txt",
#         "category": "finance",
#         "author": "LlamaIndex",
#     },
#     excluded_llm_metadata_keys=["file_name"],
#     metadata_seperator="::",
#     metadata_template="{key}=>{value}",
#     text_template="Metadata: {metadata_str}\n-----\nContent: {content}",
# )

# print(
#     "The LLM sees this: \n",
#     document.get_content(metadata_mode=MetadataMode.LLM),
# )
# print(
#     "The Embedding model sees this: \n",
#     document.get_content(metadata_mode=MetadataMode.EMBED),
# )