import tiktoken
import random
from app.config import MODEL_PRICING

try:
    encoding = tiktoken.get_encoding("cl100k_base")
except Exception:
    encoding = None

def count_tokens(text: str) -> int:
    """
    Counts tokens for given text using tiktoken cl100k_base encoding.
    Fallback to word-based heuristic if encoding fails.
    """
    if not text:
        return 0
    if encoding:
        try:
            return len(encoding.encode(str(text)))
        except Exception:
            pass
    return max(1, int(len(str(text).split()) * 1.3))

def calculate_model_cost(model_name: str, prompt_tokens: int, completion_tokens: int) -> dict:
    """
    Calculates input, output, total cost in USD and estimated latency for a target model.
    """
    model_info = MODEL_PRICING.get(model_name, MODEL_PRICING["gpt-4o"])
    
    input_price = model_info["input_cost_per_million"]
    output_price = model_info["output_cost_per_million"]
    
    input_cost = (prompt_tokens / 1_000_000.0) * input_price
    output_cost = (completion_tokens / 1_000_000.0) * output_price
    total_cost = input_cost + output_cost
    
    # Calculate realistic latency (ms)
    base_latency = model_info["base_latency_ms"]
    latency = base_latency + (prompt_tokens * 0.75) + (completion_tokens * 0.55) + random.randint(-40, 40)
    latency = max(150, int(latency))
    
    return {
        "model_name": model_name,
        "provider": model_info["provider"],
        "input_cost_usd": round(input_cost, 8),
        "output_cost_usd": round(output_cost, 8),
        "total_cost_usd": round(total_cost, 8),
        "latency_ms": latency
    }
