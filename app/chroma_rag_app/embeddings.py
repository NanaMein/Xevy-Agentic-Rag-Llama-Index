from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.embeddings.fastembed import FastEmbedEmbedding
from app.core.config import settings
from azure.identity import DefaultAzureCredential


_credential = DefaultAzureCredential()

token = _credential.get_token("https://cognitiveservices.azure.com/.default").token

azure_embedding_model = OpenAIEmbedding(
    model_name="embed-v-4-0",
    api_key=token,
    api_base=settings.azure_openai_endpoint,
)

fastembed_embedding_model = FastEmbedEmbedding(model_name="BAAI/bge-small-en-v1.5")


def test_llama_index_embeddings(embed_model) -> bool:
    try:
        embedding = embed_model.get_text_embedding(
            "Testing embedding integration with LlamaIndex."
        )
        print("Dimensions:", len(embedding))
        print("First 5 values:", embedding[:5])
        return True
    except Exception as e:
        print(f"Error occurred while testing embedding model: {e}")
        return False

# test_llama_index_embeddings(azure_embedding_model)
# test_llama_index_embeddings(fastembed_embedding_model)