from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.automation import Automation
from app.schemas.automation_schema import AutomationCreate
from app.dependencies import require_role
from app.models.automation_extras import (
    EVENT_TRIGGERS,
    CONDITIONAL_TRIGGERS
)
router=APIRouter(
    prefix="/automation",
    tags=["Automation Engine"]
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_job(
    automation:AutomationCreate,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    job=Automation(
        job_name=automation.job_name,
        trigger_type=automation.trigger_type,
        schedule=automation.schedule,
        condition=automation.condition
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return {"message":"Automation Job Created"}


@router.get("/")
def get_jobs(
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return db.query(Automation).all()


@router.post("/{job_id}/run")
def run_job(
    job_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    job=db.query(Automation).filter(Automation.id==job_id).first()

    if not job:
        raise HTTPException(404,"Job Not Found")

    job.status="Running"
    db.commit()

    return {"message":"Job Started"}


@router.post("/{job_id}/retry")
def retry_job(
    job_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    job=db.query(Automation).filter(Automation.id==job_id).first()

    if not job:
        raise HTTPException(404,"Job Not Found")

    job.retry_count+=1
    db.commit()

    return {"message":"Retry Initiated"}


@router.get("/{job_id}/monitor")
def monitor(
    job_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):

    return {
        "job_id":job_id,
        "status":"Running"
    }


@router.get("/{job_id}/queue")
def queue(
    job_id:int,
    current_user=Depends(require_role(["Admin"]))
):

    return {
        "queue":"Default Queue",
        "position":1
    }


@router.get("/{job_id}/dead-letter")
def dead_letter(
    job_id:int,
    current_user=Depends(require_role(["Admin"]))
):

    return {
        "message":"No Failed Jobs"
    }


@router.post("/{job_id}/batch")
def batch(
    job_id:int,
    current_user=Depends(require_role(["Admin"]))
):

    return {
        "message":"Batch Executed Successfully"
    }


@router.post("/{job_id}/recover")
def recover(
    job_id:int,
    current_user=Depends(require_role(["Admin"]))
):

    return {
        "message":"Failure Recovery Completed"
    }

@router.post("/{job_id}/trigger")
def create_event_trigger(
    job_id: int,
    event_name: str
):

    trigger = {
        "event": event_name
    }

    EVENT_TRIGGERS.setdefault(job_id, []).append(trigger)

    return {
        "message": "Event Trigger Added Successfully",
        "triggers": EVENT_TRIGGERS[job_id]
    }

@router.get("/{job_id}/trigger")
def get_event_triggers(job_id: int):

    return EVENT_TRIGGERS.get(job_id, [])

@router.post("/{job_id}/condition")
def create_condition(
    job_id: int,
    field: str,
    operator: str,
    value: str
):

    condition = {
        "field": field,
        "operator": operator,
        "value": value
    }

    CONDITIONAL_TRIGGERS.setdefault(job_id, []).append(condition)

    return {
        "message": "Conditional Trigger Added Successfully",
        "conditions": CONDITIONAL_TRIGGERS[job_id]
    }

@router.get("/{job_id}/condition")
def get_conditions(job_id: int):

    return CONDITIONAL_TRIGGERS.get(job_id, [])