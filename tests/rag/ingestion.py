from llama_index.core.schema import MetadataMode
from llama_index.core.node_parser import SentenceSplitter
from app.chroma_rag_app.data_sources_extration import get_local_documents

def line_cut():
    print("*---" * 50)

def line_cut_x():
    print("X--x--" * 50)


documents = get_local_documents()

parser = SentenceSplitter(chunk_size=512, chunk_overlap=50)

nodes = parser.get_nodes_from_documents(documents=documents)

new_docs = []

line_cut()
for doc in documents:
    doc.excluded_llm_metadata_keys = ["file_path", "file_name", "file_type"]
    print(doc.get_content(metadata_mode=MetadataMode.LLM))
    line_cut_x()