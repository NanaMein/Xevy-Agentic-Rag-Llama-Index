from fastapi import FastAPI
from pydantic import BaseModel
from app.chroma_rag_app.rag_workflow import chat_chroma_db
from app.chroma_rag_app.embeddings import azure_embedding_model
from app.chroma_rag_app.llm_models import azure_llm

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

@app.post("/ask-query")
def ask_query_endpoint(query_request: QueryRequest):
    response = chat_chroma_db(
        query=query_request.query,
        llm=azure_llm,
        embed=azure_embedding_model
    )
    return {"response": response}

@app.get("/")
def hello_world():
    return {"message":"Hello world"}

# uv run granian --interface asgi main:app