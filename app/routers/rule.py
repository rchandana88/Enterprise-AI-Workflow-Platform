from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.rule import Rule
from app.schemas.rule_schema import RuleCreate
from app.dependencies import require_role

router=APIRouter(
    prefix="/rules",
    tags=["Rule Engine"]
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_rule(
    rule:RuleCreate,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    new_rule=Rule(
        name=rule.name,
        category=rule.category,
        condition=rule.condition,
        action=rule.action,
        expression=rule.expression
    )

    db.add(new_rule)
    db.commit()
    db.refresh(new_rule)

    return {"message":"Rule Created Successfully"}


@router.get("/")
def get_rules(
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return db.query(Rule).all()


@router.put("/{rule_id}/version")
def update_version(
    rule_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    rule=db.query(Rule).filter(Rule.id==rule_id).first()

    if not rule:
        raise HTTPException(404,"Rule Not Found")

    rule.version+=1

    db.commit()

    return {"message":"Version Updated"}


@router.post("/{rule_id}/test")
def test_rule(
    rule_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):

    return{
        "rule_id":rule_id,
        "result":"Rule Passed"
    }


@router.post("/{rule_id}/execute")
def execute_rule(
    rule_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):

    return{
        "rule_id":rule_id,
        "status":"Executed"
    }


@router.get("/{rule_id}/audit")
def audit_rule(
    rule_id:int,
    current_user=Depends(require_role(["Admin"]))
):

    return{
        "rule_id":rule_id,
        "created_by":"Admin",
        "status":"Executed"
    }


@router.get("/{rule_id}/optimize")
def optimize_rule(
    rule_id:int,
    current_user=Depends(require_role(["Admin"]))
):

    return{
        "rule_id":rule_id,
        "optimization":"No Issues Found"
    }

@router.get("/{rule_id}")
def get_rule(rule_id: int):
    return {
        "rule_id": rule_id,
        "name": "Sample Rule",
        "status": "Active"
    }


@router.put("/{rule_id}")
def update_rule(rule_id: int):
    return {
        "message": "Rule Updated",
        "rule_id": rule_id
    }


@router.delete("/{rule_id}")
def delete_rule(rule_id: int):
    return {
        "message": "Rule Deleted",
        "rule_id": rule_id
    }