import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
WAREHOUSE_DIR = DATA_DIR / "warehouse"
PROCESSED_DIR = DATA_DIR / "processed"

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR}/ai_finops.db")

# Model Pricing Definitions (USD per Million Tokens)
MODEL_PRICING = {
    "gpt-4o": {
        "provider": "OpenAI",
        "input_cost_per_million": 5.00,
        "output_cost_per_million": 15.00,
        "base_latency_ms": 1100,
        "tier": "Premium"
    },
    "claude-opus": {
        "provider": "Anthropic",
        "input_cost_per_million": 15.00,
        "output_cost_per_million": 75.00,
        "base_latency_ms": 1700,
        "tier": "Premium"
    },
    "claude-haiku": {
        "provider": "Anthropic",
        "input_cost_per_million": 0.25,
        "output_cost_per_million": 1.25,
        "base_latency_ms": 450,
        "tier": "Lightweight"
    },
    "gemini-flash": {
        "provider": "Google",
        "input_cost_per_million": 0.35,
        "output_cost_per_million": 1.05,
        "base_latency_ms": 550,
        "tier": "Lightweight"
    }
}

# Default Optimization Mapping (Original Model -> Recommended Model by Complexity)
ROUTING_TARGETS = {
    "Simple": {
        "gpt-4o": "claude-haiku",
        "claude-opus": "claude-haiku",
        "gemini-flash": "gemini-flash",
        "claude-haiku": "claude-haiku"
    },
    "Medium": {
        "claude-opus": "gpt-4o",
        "gpt-4o": "gemini-flash",
        "gemini-flash": "gemini-flash",
        "claude-haiku": "gemini-flash"
    },
    "Complex": {
        "claude-opus": "claude-opus",
        "gpt-4o": "gpt-4o",
        "gemini-flash": "gpt-4o",
        "claude-haiku": "gpt-4o"
    }
}
