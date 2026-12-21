from llama_index.core.schema import MetadataMode
from app.chroma_rag_app.data_sources_extration import get_local_documents

def line_cut():
    print("*---" * 50)

def line_cut_x():
    print("X--x--" * 50)


documents = get_local_documents()


line_cut()
for orig_doc in documents:
    print(orig_doc)
    line_cut_x()
print(documents)
line_cut()
new_docs = []
for doc in documents:
    doc.get_content(metadata_mode=MetadataMode.EMBED)
    new_docs.append(doc)
    line_cut_x()

print(new_docs)