from langchain_openai import (ChatOpenAI, OpenAIEmbeddings)

def get_openai_base_url(endpoint: str) -> str:
    return f"{endpoint.rstrip('/')}/openai/v1/"

def get_primary_language_model(azure_foundry_model_name, endpoint, azure_foundry_api_key):
    llm = ChatOpenAI(
        model=azure_foundry_model_name,
        base_url=get_openai_base_url(endpoint),
        api_key=azure_foundry_api_key,
    )
    return llm

def get_embeddings_model(azure_foundry_embedding_model_name, endpoint, azure_foundry_api_key):
    embeddings_model = OpenAIEmbeddings(
        model=azure_foundry_embedding_model_name,
        base_url=get_openai_base_url(endpoint),
        api_key=azure_foundry_api_key,
    )
    return embeddings_model