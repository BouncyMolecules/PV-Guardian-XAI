from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uuid
import hashlib
import json
from datetime import datetime
import asyncio

# Your database connection would go here
# For prototype, use in-memory storage
decisions_db = []
reviews_db = []

app = FastAPI(title="PV Guardian Prototype")

class AIInput(BaseModel):
    model_id: str
    input_data: Dict[str, Any]
    ai_output: Dict[str, Any]

class ReviewInput(BaseModel):
    governance_id: str
    reviewer_id: str
    decision: str
    comment: Optional[str] = None

@app.post("/api/v1/log_decision")
async def log_ai_decision(data: AIInput):
    """Log an AI decision - IMMUTABLE"""
    decision_id = str(uuid.uuid4())
    timestamp = datetime.utcnow().isoformat()
    
    # Create immutable hash
    input_str = json.dumps(data.input_data, sort_keys=True)
    input_hash = hashlib.sha256(input_str.encode()).hexdigest()
    
    decision_record = {
        "governance_id": decision_id,
        "model_id": data.model_id,
        "input_data": data.input_data,
        "ai_output": data.ai_output,
        "input_hash": input_hash,
        "logged_at": timestamp
    }
    
    decisions_db.append(decision_record)
    
    return {
        "governance_id": decision_id,
        "status": "logged",
        "timestamp": timestamp
    }

@app.post("/api/v1/log_review")
async def log_human_review(review: ReviewInput):
    """Log human review decision"""
    review_record = {
        "review_id": str(uuid.uuid4()),
        **review.dict(),
        "reviewed_at": datetime.utcnow().isoformat()
    }
    
    reviews_db.append(review_record)
    
    return {"status": "review_logged", "review_id": review_record["review_id"]}

@app.get("/api/v1/decisions")
async def get_decisions(limit: int = 50):
    """Get recent decisions for review queue"""
    return {
        "count": len(decisions_db),
        "decisions": decisions_db[-limit:] if decisions_db else []
    }

@app.get("/api/v1/metrics")
async def get_metrics():
    """Calculate basic metrics"""
    if not decisions_db:
        return {"total": 0, "metrics": {}}
    
    # Simple metric: count by model
    models = {}
    for decision in decisions_db:
        model = decision["model_id"]
        models[model] = models.get(model, 0) + 1
    
    return {
        "total_decisions": len(decisions_db),
        "by_model": models,
        "total_reviews": len(reviews_db)
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}