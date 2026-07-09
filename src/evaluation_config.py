"""
Centralized AI configuration.

This file is the single source of truth for AI providers,
models, retrieval settings, chunking and future AI components.
"""

# ==========================================================
# Model Registry
# ==========================================================

OLLAMA_MODELS = {
    "llama31_8b": "llama3.1:8b",
    "qwen25_3b": "qwen2.5:3b",
}

GROQ_MODELS = {
    "llama33_70b": "llama-3.3-70b-versatile",
    "gpt_oss_120b": "openai/gpt-oss-120b",
}

# ==========================================================
# Active Providers
# ==========================================================

# Supported:
# "ollama"
# "groq"

ANSWER_PROVIDER = "groq"

EVALUATION_PROVIDER = "ollama"

# ==========================================================
# Provider Configurations
# ==========================================================

PROVIDERS = {

    # ======================================================
    # Ollama
    # ======================================================

    "ollama": {
        "answer": {
            "model": OLLAMA_MODELS["llama31_8b"],
            "temperature": 0.3,
        },

        "evaluation": {
            "model": OLLAMA_MODELS["qwen25_3b"],
            "temperature": 0.0,
        },
    },

    # ======================================================
    # Groq
    # ======================================================

    "groq": {
        "api_key_env": "GROQ_API_KEY",
        "answer": {
            "model": GROQ_MODELS["llama33_70b"],
            "temperature": 0.3,
        },

        "evaluation": {
            "model": GROQ_MODELS["llama33_70b"],
            "temperature": 0.0,
        },
    },

    # ======================================================
    # Future Providers
    # ======================================================

    # "openai": {},
    # "gemini": {},
    # "anthropic": {},
    # "azure_openai": {},
    # "lmstudio": {},
    # "vllm": {},
}

# ==========================================================
# Embedding
# ==========================================================

EMBEDDING = {
    "provider": "huggingface",
    "model": "sentence-transformers/all-MiniLM-L6-v2",
}

# ==========================================================
# Retrieval
# ==========================================================

RETRIEVAL = {
    "vector_db": "faiss",
    "strategy": "hybrid",
    "top_k": 3,
    "similarity_threshold": 1.5,
}

HYBRID_RETRIEVAL = {
    "fusion": "rrf",
    "rrf_k": 60,
}

# ==========================================================
# Chunking
# ==========================================================

CHUNKING = {

    # recursive | semantic
    "strategy": "semantic",

    # RecursiveCharacterTextSplitter
    "chunk_size": 500,
    "chunk_overlap": 100,

    # SemanticChunker
    "breakpoint_threshold_type": "percentile",
    "breakpoint_threshold_amount": 95,
}

# ==========================================================
# Future AI Components
# ==========================================================

RERANKER = {
    "enabled": True,
    "model": "cross-encoder/ms-marco-MiniLM-L-6-v2",
    "candidate_k": 10,
    "final_k": 3,
}

OCR = {
    "enabled": False,
    "provider": None,
    "model": None,
}

VISION = {
    "enabled": False,
    "provider": None,
    "model": None,
}