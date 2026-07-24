from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.workflow import Workflow
from app.schemas.workflow_schema import WorkflowCreate
from app.dependencies import require_role
from app.models.workflow_template import WORKFLOW_TEMPLATES
router=APIRouter(
    prefix="/workflows",
    tags=["Workflows"]
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_workflow(
    workflow:WorkflowCreate,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    obj=Workflow(
        name=workflow.name,
        description=workflow.description
    )

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return {"message":"Workflow Created"}


@router.get("/")
def get_workflows(
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return db.query(Workflow).all()


@router.put("/{workflow_id}/publish")
def publish(
    workflow_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    workflow=db.query(Workflow).filter(
        Workflow.id==workflow_id
    ).first()

    if not workflow:
        raise HTTPException(404,"Workflow Not Found")

    workflow.status="Published"

    db.commit()

    return {"message":"Workflow Published"}


@router.put("/{workflow_id}/version")
def version(
    workflow_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    workflow=db.query(Workflow).filter(
        Workflow.id==workflow_id
    ).first()

    if not workflow:
        raise HTTPException(404,"Workflow Not Found")

    workflow.version+=1

    db.commit()

    return {"message":"Version Updated"}


@router.post("/{workflow_id}/execute")
def execute(
    workflow_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):

    return {
        "workflow_id":workflow_id,
        "status":"Executed Successfully"
    }


@router.get("/{workflow_id}/history")
def history(
    workflow_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):

    return {
        "workflow_id":workflow_id,
        "version_history":[
            "Version 1",
            "Version 2"
        ]
    }

@router.get("/{workflow_id}/model")
def workflow_model(workflow_id: int):
    return {
        "workflow_id": workflow_id,
        "nodes": [
            "Start",
            "Approval",
            "Email",
            "End"
        ]
    }


@router.post("/{workflow_id}/validate")
def validate_workflow(workflow_id: int):
    return {
        "workflow_id": workflow_id,
        "status": "Workflow Valid"
    }


@router.post("/{workflow_id}/schedule")
def schedule_workflow(workflow_id: int):
    return {
        "workflow_id": workflow_id,
        "schedule": "Daily 09:00 AM",
        "message": "Workflow Scheduled"
    }


@router.post("/{workflow_id}/rollback")
def rollback_workflow(workflow_id: int):
    return {
        "workflow_id": workflow_id,
        "message": "Workflow Rolled Back"
    }
@router.post("/templates")
def create_workflow_template(
    name: str,
    description: str
):

    template = {
        "id": len(WORKFLOW_TEMPLATES) + 1,
        "name": name,
        "description": description
    }

    WORKFLOW_TEMPLATES.append(template)

    return {
        "message": "Workflow Template Created Successfully",
        "template": template
    }

@router.get("/templates")
def get_workflow_templates():

    return WORKFLOW_TEMPLATES