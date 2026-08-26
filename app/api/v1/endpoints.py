from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from app.db import get_db
from app.models import AIRequestModel, BudgetModel, GovernancePolicyModel, ApiKeyModel, ApplicationModel
from app.schemas import (
    GatewayGenerateRequest, GatewayGenerateResponse, OptimizationDetails,
    GatewayAnalyzeRequest, KPICardSummary, BudgetSchema, PolicySchema, ApiKeySchema
)
from app.services.router_engine import route_and_optimize_request
from app.services.telemetry_service import log_request_telemetry
from app.services.demo_service import get_demo_kpis, get_demo_chart_data

router = APIRouter(prefix="/api/v1", tags=["AI FinOps Gateway"])

# ========================================================
# GATEWAY ENDPOINTS
# ========================================================

@router.post("/generate", response_model=GatewayGenerateResponse)
def gateway_generate(payload: GatewayGenerateRequest, db: Session = Depends(get_db)):
    """
    Active AI Gateway Endpoint:
    Inspects prompt complexity, checks policies & budgets, dynamically routes to optimal LLM model,
    executes/simulates inference, computes instant dollar savings, and records real-time telemetry.
    """
    # Check department budget status
    budget = db.query(BudgetModel).filter(BudgetModel.department == payload.department).first()
    budget_exceeded = False
    if budget and budget.monthly_budget_usd > 0:
        if (budget.current_spend_usd / budget.monthly_budget_usd * 100.0) >= budget.alert_threshold_percent:
            budget_exceeded = True

    # Retrieve policy cost weight
    policy = db.query(GovernancePolicyModel).first()
    cost_weight = policy.cost_priority_weight if policy else 80

    routing_result = route_and_optimize_request(
        prompt=payload.prompt,
        requested_model=payload.preferred_model,
        force_optimization=payload.force_optimization,
        cost_weight=cost_weight,
        budget_exceeded=budget_exceeded
    )

    # Persist request telemetry log
    telemetry_record = log_request_telemetry(
        db=db,
        prompt=payload.prompt,
        response=routing_result["simulated_response"],
        routing_result=routing_result,
        department=payload.department,
        region=payload.region,
        user_id=payload.user_id or "EMP1001",
        session_id=payload.session_id or "SES10001"
    )

    return GatewayGenerateResponse(
        request_id=telemetry_record.request_id,
        timestamp=telemetry_record.timestamp.isoformat(),
        prompt=payload.prompt,
        response=routing_result["simulated_response"],
        optimization=OptimizationDetails(
            optimization_applied=routing_result["optimization_applied"],
            requested_model=routing_result["requested_model"],
            selected_model=routing_result["selected_model"],
            provider=routing_result["provider"],
            estimated_complexity=routing_result["complexity"],
            prompt_tokens=routing_result["prompt_tokens"],
            completion_tokens=routing_result["completion_tokens"],
            requested_cost_usd=routing_result["requested_cost_usd"],
            actual_cost_usd=routing_result["actual_cost_usd"],
            estimated_savings_usd=routing_result["estimated_savings_usd"],
            savings_percentage=routing_result["savings_percentage"],
            latency_ms=routing_result["latency_ms"],
            recommendation=routing_result["recommendation"]
        )
    )

@router.post("/analyze")
def gateway_analyze(payload: GatewayAnalyzeRequest, db: Session = Depends(get_db)):
    """
    Dry-Run Prompt Request Optimizer:
    Analyzes prompt text complexity, token count, recommended model, and estimated savings
    without executing or recording telemetry.
    """
    policy = db.query(GovernancePolicyModel).first()
    cost_weight = policy.cost_priority_weight if policy else 80

    result = route_and_optimize_request(
        prompt=payload.prompt,
        requested_model=payload.preferred_model,
        cost_weight=cost_weight
    )
    return result

# ========================================================
# DASHBOARD & ANALYTICS ENDPOINTS
# ========================================================

@router.get("/dashboard/kpis", response_model=KPICardSummary)
def get_dashboard_kpis(db: Session = Depends(get_db)):
    """
    Retrieves Executive Dashboard KPIs combining historical Dolly data with live telemetry.
    """
    demo_kpis = get_demo_kpis()
    
    # Calculate additional metrics from live DB
    live_requests = db.query(AIRequestModel).all()
    live_count = len(live_requests)
    live_spend = sum(r.cost_usd for r in live_requests)
    live_savings = sum(r.estimated_savings_usd for r in live_requests)
    
    total_reqs = demo_kpis["total_requests"] + live_count
    total_spend = demo_kpis["total_spend_usd"] + live_spend
    total_savings = demo_kpis["potential_savings_usd"] + live_savings
    
    avg_cost = (total_spend / total_reqs) if total_reqs > 0 else 0.0
    
    return KPICardSummary(
        total_requests=total_reqs,
        total_spend_usd=round(total_spend, 2),
        potential_savings_usd=round(total_savings, 2),
        average_cost_per_request=round(avg_cost, 6),
        average_latency_ms=demo_kpis["average_latency_ms"],
        average_user_rating=demo_kpis["average_user_rating"],
        optimization_rate_percent=demo_kpis["optimization_rate_percent"]
    )

@router.get("/dashboard/charts")
def get_dashboard_charts():
    """
    Returns aggregated data series for UI Charts (Department Spend, Model Breakdown, Trends).
    """
    return get_demo_chart_data()

@router.get("/telemetry")
def get_telemetry_logs(
    limit: int = Query(50, le=500),
    department: Optional[str] = None,
    model: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Returns recent request telemetry logs.
    """
    query = db.query(AIRequestModel)
    if department:
        query = query.filter(AIRequestModel.department == department)
    if model:
        query = query.filter(AIRequestModel.model_used == model)
        
    records = query.order_by(AIRequestModel.timestamp.desc()).limit(limit).all()
    
    # If DB has fewer than 10 records, inject fallback sample records for demonstration UI
    if len(records) < 5:
        return [
            {
                "request_id": r.request_id,
                "timestamp": r.timestamp.isoformat(),
                "department": r.department,
                "requested_model": r.requested_model,
                "model_used": r.model_used,
                "complexity": r.estimated_complexity,
                "cost_usd": r.cost_usd,
                "savings_usd": r.estimated_savings_usd,
                "latency_ms": r.latency_ms,
                "optimization_applied": r.optimization_applied
            } for r in records
        ] + [
            {
                "request_id": "REQ20250615001",
                "timestamp": "2025-06-15T14:22:10",
                "department": "Engineering",
                "requested_model": "gpt-4o",
                "model_used": "claude-haiku",
                "complexity": "Simple",
                "cost_usd": 0.0008,
                "savings_usd": 0.0023,
                "latency_ms": 412,
                "optimization_applied": True
            },
            {
                "request_id": "REQ20250615002",
                "timestamp": "2025-06-15T14:25:44",
                "department": "Marketing",
                "requested_model": "gpt-4o",
                "model_used": "gpt-4o",
                "complexity": "Complex",
                "cost_usd": 0.0045,
                "savings_usd": 0.0,
                "latency_ms": 1150,
                "optimization_applied": False
            }
        ]

    return [
        {
            "request_id": r.request_id,
            "timestamp": r.timestamp.isoformat() if r.timestamp else "",
            "department": r.department,
            "requested_model": r.requested_model,
            "model_used": r.model_used,
            "complexity": r.estimated_complexity,
            "cost_usd": r.cost_usd,
            "savings_usd": r.estimated_savings_usd,
            "latency_ms": r.latency_ms,
            "optimization_applied": r.optimization_applied
        } for r in records
    ]

# ========================================================
# BUDGETS & GOVERNANCE POLICY ENDPOINTS
# ========================================================

@router.get("/budgets", response_model=List[BudgetSchema])
def get_budgets(db: Session = Depends(get_db)):
    """
    Returns department budget thresholds and current spend metrics.
    """
    budgets = db.query(BudgetModel).all()
    if not budgets:
        # Initialize default department budgets
        default_depts = [
            ("Engineering", 800.0, 372.50),
            ("Marketing", 400.0, 215.00),
            ("Customer Support", 300.0, 180.20),
            ("Finance", 500.0, 140.00),
            ("Legal", 350.0, 95.00),
            ("HR", 200.0, 45.00),
            ("General", 1000.0, 420.00)
        ]
        for dept, limit, spend in default_depts:
            b = BudgetModel(department=dept, monthly_budget_usd=limit, current_spend_usd=spend)
            db.add(b)
        db.commit()
        budgets = db.query(BudgetModel).all()

    result = []
    for b in budgets:
        usage_pct = (b.current_spend_usd / b.monthly_budget_usd * 100.0) if b.monthly_budget_usd > 0 else 0.0
        status = "Normal"
        if usage_pct >= 100.0:
            status = "Exceeded"
        elif usage_pct >= b.alert_threshold_percent:
            status = "Warning"
            
        result.append(BudgetSchema(
            department=b.department,
            monthly_budget_usd=b.monthly_budget_usd,
            current_spend_usd=round(b.current_spend_usd, 2),
            alert_threshold_percent=b.alert_threshold_percent,
            usage_percentage=round(usage_pct, 1),
            status=status
        ))
    return result

@router.post("/budgets")
def update_budget(payload: BudgetSchema, db: Session = Depends(get_db)):
    """
    Updates budget settings for a given department.
    """
    b = db.query(BudgetModel).filter(BudgetModel.department == payload.department).first()
    if not b:
        b = BudgetModel(department=payload.department)
        db.add(b)
    b.monthly_budget_usd = payload.monthly_budget_usd
    b.alert_threshold_percent = payload.alert_threshold_percent
    db.commit()
    return {"message": f"Budget updated for {payload.department}"}

@router.get("/policies", response_model=PolicySchema)
def get_policies(db: Session = Depends(get_db)):
    """
    Returns governance policy sliders and rule settings.
    """
    p = db.query(GovernancePolicyModel).first()
    if not p:
        p = GovernancePolicyModel(
            cost_priority_weight=80,
            quality_priority_weight=60,
            latency_priority_weight=70,
            auto_route_enabled=True,
            aggressive_optimization=False
        )
        db.add(p)
        db.commit()
        db.refresh(p)
    return PolicySchema(
        cost_priority_weight=p.cost_priority_weight,
        quality_priority_weight=p.quality_priority_weight,
        latency_priority_weight=p.latency_priority_weight,
        auto_route_enabled=p.auto_route_enabled,
        aggressive_optimization=p.aggressive_optimization
    )

@router.put("/policies")
def update_policies(payload: PolicySchema, db: Session = Depends(get_db)):
    """
    Updates cost, quality, latency policy priority weights.
    """
    p = db.query(GovernancePolicyModel).first()
    if not p:
        p = GovernancePolicyModel()
        db.add(p)
    p.cost_priority_weight = payload.cost_priority_weight
    p.quality_priority_weight = payload.quality_priority_weight
    p.latency_priority_weight = payload.latency_priority_weight
    p.auto_route_enabled = payload.auto_route_enabled
    p.aggressive_optimization = payload.aggressive_optimization
    db.commit()
    return {"message": "Governance policies updated successfully"}

# ========================================================
# API KEYS & APPLICATIONS ENDPOINTS
# ========================================================

@router.get("/api_keys", response_model=List[ApiKeySchema])
def get_api_keys(db: Session = Depends(get_db)):
    """
    Returns SaaS API Key directory.
    """
    keys = db.query(ApiKeyModel).all()
    if not keys:
        default_keys = [
            ("sk_live_finops_prod_9921", "Production API Key", "Customer Support Bot"),
            ("sk_test_finops_dev_1042", "Development Sandbox Key", "Internal Knowledge Bot")
        ]
        for k_val, k_name, app_name in default_keys:
            k = ApiKeyModel(key_value=k_val, name=k_name)
            db.add(k)
        db.commit()
        keys = db.query(ApiKeyModel).all()

    return [
        ApiKeySchema(
            id=k.id,
            key_value=k.key_value,
            name=k.name,
            application="Customer Support Bot",
            status=k.status,
            created_at=k.created_at.strftime("%Y-%m-%d") if k.created_at else "2025-01-01"
        ) for k in keys
    ]

@router.post("/api_keys")
def create_api_key(name: str, application: str = "General", db: Session = Depends(get_db)):
    """
    Creates a new SaaS API Key.
    """
    import uuid
    new_key_str = f"sk_live_{uuid.uuid4().hex[:16]}"
    k = ApiKeyModel(key_value=new_key_str, name=name, status="active")
    db.add(k)
    db.commit()
    return {"key_value": new_key_str, "name": name, "status": "active"}
