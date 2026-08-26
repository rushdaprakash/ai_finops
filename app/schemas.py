from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class GatewayGenerateRequest(BaseModel):
    prompt: str = Field(..., description="LLM instruction or user prompt text")
    preferred_model: str = Field("gpt-4o", description="Target model requested by client app")
    department: str = Field("General", description="Department initiating request")
    region: str = Field("North America", description="Geographic region")
    user_id: Optional[str] = Field("EMP1001", description="Identifier of calling user")
    session_id: Optional[str] = Field("SES10001", description="Active session ID")
    force_optimization: Optional[bool] = Field(None, description="Override policy setting to force or skip optimization")

class GatewayAnalyzeRequest(BaseModel):
    prompt: str
    preferred_model: str = "gpt-4o"

class OptimizationDetails(BaseModel):
    optimization_applied: bool
    requested_model: str
    selected_model: str
    provider: str
    estimated_complexity: str
    prompt_tokens: int
    completion_tokens: int
    requested_cost_usd: float
    actual_cost_usd: float
    estimated_savings_usd: float
    savings_percentage: float
    latency_ms: int
    recommendation: str

class GatewayGenerateResponse(BaseModel):
    request_id: str
    timestamp: str
    prompt: str
    response: str
    optimization: OptimizationDetails

class KPICardSummary(BaseModel):
    total_requests: int
    total_spend_usd: float
    potential_savings_usd: float
    average_cost_per_request: float
    average_latency_ms: float
    average_user_rating: float
    optimization_rate_percent: float

class BudgetSchema(BaseModel):
    department: str
    monthly_budget_usd: float
    current_spend_usd: float
    alert_threshold_percent: float
    usage_percentage: float
    status: str

class PolicySchema(BaseModel):
    cost_priority_weight: int
    quality_priority_weight: int
    latency_priority_weight: int
    auto_route_enabled: bool
    aggressive_optimization: bool

class ApiKeySchema(BaseModel):
    id: int
    key_value: str
    name: str
    application: Optional[str] = "General"
    status: str
    created_at: str
