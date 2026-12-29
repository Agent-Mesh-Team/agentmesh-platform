"""Constructors for free, local model providers."""

from app.config import provider_config


def create_llm():
    config = provider_config()
    if config.llm_provider != "ollama":
        raise ValueError(f"Unsupported local LLM provider: {config.llm_provider}")
    from langchain_ollama import ChatOllama

    return ChatOllama(model=config.llm_model, base_url=config.ollama_base_url)


def create_embeddings():
    config = provider_config()
    if config.embedding_provider == "ollama":
        from langchain_ollama import OllamaEmbeddings

        return OllamaEmbeddings(model=config.embedding_model, base_url=config.ollama_base_url)
    if config.embedding_provider == "sentence-transformers":
        try:
            from langchain_huggingface import HuggingFaceEmbeddings

            return HuggingFaceEmbeddings(model_name=config.embedding_model)
        except ImportError as exc:
            raise RuntimeError("Install langchain-huggingface and sentence-transformers for this embedding provider") from exc
    raise ValueError(f"Unsupported embedding provider: {config.embedding_provider}")
