# Life Design Backend

## How to Run
pip install -r requirements.txt
uvicorn app.main:app --reload

## API Endpoints
POST /activities  
GET /dashboard/{goal_id}  
GET /insights/optimization

## Description
This service tracks user activities and provides productivity insights using a clean
service and repository-based architecture.
