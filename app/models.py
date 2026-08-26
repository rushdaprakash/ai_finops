from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, ForeignKey
from datetime import datetime
from app.db import Base

class AIRequestModel(Base):
    __tablename__ = "fact_ai_usage"

    request_id = Column(String(50), primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    session_id = Column(String(50), index=True)
    user_id = Column(String(50), index=True)
    department = Column(String(50), default="General", index=True)
    region = Column(String(50), default="North America", index=True)
    
    prompt = Column(Text, nullable=True)
    response = Column(Text, nullable=True)
    
    requested_model = Column(String(50), nullable=False)
    model_used = Column(String(50), nullable=False, index=True)
    provider = Column(String(50), default="OpenAI")
    
    prompt_tokens = Column(Integer, default=0)
    completion_tokens = Column(Integer, default=0)
    latency_ms = Column(Integer, default=0)
    user_rating = Column(Integer, default=5)
    retry_count = Column(Integer, default=0)
    error_flag = Column(Boolean, default=False)
    
    cost_usd = Column(Float, default=0.0)
    input_cost_usd = Column(Float, default=0.0)
    output_cost_usd = Column(Float, default=0.0)
    
    estimated_complexity = Column(String(25), default="Simple")
    recommendations = Column(Text, default="No Action Needed")
    estimated_savings_usd = Column(Float, default=0.0)
    optimization_applied = Column(Boolean, default=False)


class ApplicationModel(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    department = Column(String(50), nullable=False)
    description = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)


class ApiKeyModel(Base):
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, autoincrement=True)
    key_value = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    application_id = Column(Integer, ForeignKey("applications.id"), nullable=True)
    status = Column(String(20), default="active")
    created_at = Column(DateTime, default=datetime.utcnow)


class BudgetModel(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True, autoincrement=True)
    department = Column(String(50), unique=True, nullable=False)
    monthly_budget_usd = Column(Float, default=500.0)
    current_spend_usd = Column(Float, default=0.0)
    alert_threshold_percent = Column(Float, default=80.0)
    updated_at = Column(DateTime, default=datetime.utcnow)


class GovernancePolicyModel(Base):
    __tablename__ = "governance_policies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cost_priority_weight = Column(Integer, default=80)
    quality_priority_weight = Column(Integer, default=60)
    latency_priority_weight = Column(Integer, default=70)
    auto_route_enabled = Column(Boolean, default=True)
    aggressive_optimization = Column(Boolean, default=False)
    updated_at = Column(DateTime, default=datetime.utcnow)
