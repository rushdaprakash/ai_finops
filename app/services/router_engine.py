from app.config import ROUTING_TARGETS, MODEL_PRICING
from app.services.complexity_engine import estimate_complexity
from app.services.pricing_engine import count_tokens, calculate_model_cost
from app.services.policy_engine import PolicyEngine

def route_and_optimize_request(
    prompt: str,
    requested_model: str = "gpt-4o",
    force_optimization: bool = None,
    cost_weight: int = 80,
    budget_exceeded: bool = False
) -> dict:
    """
    Core Model Router decision engine.
    Inspects prompt complexity, checks policy rules, selects the optimal target model,
    and returns token counts, costs, savings, and optimization metadata.
    """
    if requested_model not in MODEL_PRICING:
        requested_model = "gpt-4o"
        
    complexity = estimate_complexity(prompt)
    prompt_tokens = count_tokens(prompt)
    
    # Estimate completion tokens (proportional to prompt + baseline response length)
    estimated_completion_tokens = max(20, int(prompt_tokens * 1.8) + 15)
    
    policy_engine = PolicyEngine(cost_weight=cost_weight)
    
    # Determine whether optimization should be applied
    if force_optimization is not None:
        should_optimize = force_optimization
    else:
        should_optimize = policy_engine.evaluate_routing_policy(complexity, requested_model, budget_exceeded)
        
    # Calculate baseline requested cost
    requested_cost_data = calculate_model_cost(requested_model, prompt_tokens, estimated_completion_tokens)
    requested_cost = requested_cost_data["total_cost_usd"]
    
    if should_optimize:
        recommended_model = ROUTING_TARGETS.get(complexity, {}).get(requested_model, requested_model)
    else:
        recommended_model = requested_model
        
    actual_cost_data = calculate_model_cost(recommended_model, prompt_tokens, estimated_completion_tokens)
    actual_cost = actual_cost_data["total_cost_usd"]
    
    savings = max(0.0, requested_cost - actual_cost)
    savings_pct = (savings / requested_cost * 100.0) if requested_cost > 0 else 0.0
    
    is_rerouted = (recommended_model != requested_model)
    
    recommendation_text = "No Action Needed"
    if is_rerouted:
        recommendation_text = f"Auto-routed from {requested_model} to {recommended_model} ({complexity} complexity)"
    elif complexity == "Simple" and requested_model in ["gpt-4o", "claude-opus"]:
        recommendation_text = f"Recommendation: Switch to Claude Haiku for Simple tasks"
        
    # Simulated execution response text
    simulated_response = f"[Simulated Response from {recommended_model} ({MODEL_PRICING[recommended_model]['provider']})]: Request processed successfully."
    
    return {
        "complexity": complexity,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": estimated_completion_tokens,
        "requested_model": requested_model,
        "selected_model": recommended_model,
        "provider": MODEL_PRICING[recommended_model]["provider"],
        "requested_cost_usd": round(requested_cost, 8),
        "actual_cost_usd": round(actual_cost, 8),
        "estimated_savings_usd": round(savings, 8),
        "savings_percentage": round(savings_pct, 2),
        "latency_ms": actual_cost_data["latency_ms"],
        "optimization_applied": is_rerouted,
        "recommendation": recommendation_text,
        "simulated_response": simulated_response
    }
