from fastapi import APIRouter
from app.models.activity import Activity
from app.repositories.in_memory import InMemoryActivityRepository
from app.services.insights import (
    consistency_index,
    health_threshold_warning,
    recommendation_engine
)

router = APIRouter()
repo = InMemoryActivityRepository()

@router.post("/activities")
def add_activity(activity: Activity):
    repo.add_activity(activity)
    return {"message": "Activity logged successfully"}

@router.get("/dashboard/{goal_id}")
def dashboard(goal_id: str):
    activities = repo.get_by_goal(goal_id)
    return {
        "goal_id": goal_id,
        "total_activities": len(activities),
        "consistency_index": consistency_index(activities),
        "wellness_warning": health_threshold_warning(activities),
        "activities": activities
    }

@router.get("/insights/optimization")
def optimization():
    activities = repo.get_all()
    return {"recommendation": recommendation_engine(activities)}
