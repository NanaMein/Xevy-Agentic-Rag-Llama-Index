from azure.identity import DefaultAzureCredential
from llama_index.llms.openai import OpenAI
from app.core.config import settings

_credential = DefaultAzureCredential()

_api_key = _credential.get_token("https://cognitiveservices.azure.com/.default").token

azure_llm = OpenAI(
    model="gpt-6-luna",
    api_base=settings.azure_openai_endpoint,
    api_key=_api_key,
)

def get_azure_llm_model(model_name: str = "gpt-6-luna") -> OpenAI:
    return OpenAI(
        model=model_name,
        api_base=settings.azure_openai_endpoint,
        api_key=_api_key,
    )

def test_llama_index_llm_model(llm_model):
    try:
        response=llm_model.complete("What is the capital of France")
        print(f"Response: {response}")
        return True
    except Exception as e:
        print(f"Exception error:: {e!s}")
        return False

# test_llama_index_llm_model(azure_llm)