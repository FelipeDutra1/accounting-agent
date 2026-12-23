"""Criação do objeto LLM ."""

from langchain_google_genai import ChatGoogleGenerativeAI

from accounting_agent import config


def get_llm():
    """Retorna o LLM configurado com a chave lida do .env."""
    api_key = config.GOOGLE_API_KEY
    if not api_key or api_key == "cole-sua-chave-aqui":
        raise RuntimeError("Coloque sua GOOGLE_API_KEY no arquivo .env")

    return ChatGoogleGenerativeAI(
        model=config.LLM_MODEL,
        api_key=api_key,
    )