import uuid
from datetime import datetime
from sqlalchemy.orm import Session
from app.models import AIRequestModel, BudgetModel

def log_request_telemetry(
    db: Session,
    prompt: str,
    response: str,
    routing_result: dict,
    department: str = "General",
    region: str = "North America",
    user_id: str = "EMP1001",
    session_id: str = "SES10001"
) -> AIRequestModel:
    """
    Logs an executed gateway request to the fact table and updates department spend tracking.
    """
    request_id = f"REQ{datetime.utcnow().strftime('%Y%m%d%H%M%S')}{uuid.uuid4().hex[:4].upper()}"
    
    request_entry = AIRequestModel(
        request_id=request_id,
        timestamp=datetime.utcnow(),
        session_id=session_id,
        user_id=user_id,
        department=department,
        region=region,
        prompt=prompt,
        response=response,
        requested_model=routing_result["requested_model"],
        model_used=routing_result["selected_model"],
        provider=routing_result["provider"],
        prompt_tokens=routing_result["prompt_tokens"],
        completion_tokens=routing_result["completion_tokens"],
        latency_ms=routing_result["latency_ms"],
        user_rating=5,
        retry_count=0,
        error_flag=False,
        cost_usd=routing_result["actual_cost_usd"],
        input_cost_usd=round(routing_result["actual_cost_usd"] * 0.3, 8),
        output_cost_usd=round(routing_result["actual_cost_usd"] * 0.7, 8),
        estimated_complexity=routing_result["complexity"],
        recommendations=routing_result["recommendation"],
        estimated_savings_usd=routing_result["estimated_savings_usd"],
        optimization_applied=routing_result["optimization_applied"]
    )
    
    db.add(request_entry)
    
    # Update department budget spend
    budget = db.query(BudgetModel).filter(BudgetModel.department == department).first()
    if budget:
        budget.current_spend_usd += routing_result["actual_cost_usd"]
        budget.updated_at = datetime.utcnow()
    else:
        new_budget = BudgetModel(
            department=department,
            monthly_budget_usd=500.0,
            current_spend_usd=routing_result["actual_cost_usd"]
        )
        db.add(new_budget)
        
    db.commit()
    db.refresh(request_entry)
    return request_entry
