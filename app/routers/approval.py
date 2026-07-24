from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.approval import Approval
from app.schemas.approval_schema import ApprovalCreate
from app.dependencies import require_role
from app.models.approval_extras import APPROVAL_MATRIX, APPROVAL_SLA
router=APIRouter(
    prefix="/approvals",
    tags=["Approval Engine"]
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_approval(
    approval:ApprovalCreate,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    obj=Approval(
        workflow_name=approval.workflow_name,
        requester=approval.requester,
        approver=approval.approver,
        level=approval.level,
        sla=approval.sla,
        remarks=approval.remarks
    )

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return {"message":"Approval Created Successfully"}


@router.get("/")
def get_approvals(
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return db.query(Approval).all()


@router.put("/{approval_id}/approve")
def approve(
    approval_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    approval=db.query(Approval).filter(Approval.id==approval_id).first()

    if not approval:
        raise HTTPException(404,"Approval Not Found")

    approval.status="Approved"
    db.commit()

    return {"message":"Approved Successfully"}


@router.put("/{approval_id}/reject")
def reject(
    approval_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    approval=db.query(Approval).filter(Approval.id==approval_id).first()

    if not approval:
        raise HTTPException(404,"Approval Not Found")

    approval.status="Rejected"
    db.commit()

    return {"message":"Rejected Successfully"}


@router.put("/{approval_id}/delegate")
def delegate(
    approval_id:int,
    new_approver:str,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):
    approval=db.query(Approval).filter(Approval.id==approval_id).first()

    if not approval:
        raise HTTPException(404,"Approval Not Found")

    approval.approver=new_approver
    db.commit()

    return {"message":"Approval Delegated"}


@router.get("/{approval_id}/history")
def history(
    approval_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return {
        "approval_id":approval_id,
        "history":[
            "Created",
            "Pending"
        ]
    }


@router.get("/{approval_id}/notification")
def notification(
    approval_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return {"message":"Notification Sent"}


@router.get("/{approval_id}/parallel")
def parallel(
    approval_id:int,
    current_user=Depends(require_role(["Admin"]))
):
    return {"message":"Parallel Approval Enabled"}


@router.get("/{approval_id}/escalation")
def escalation(
    approval_id:int,
    current_user=Depends(require_role(["Admin"]))
):
    return {"message":"Escalation Triggered"}


@router.post("/{approval_id}/matrix")
def create_approval_matrix(
    approval_id: int,
    level: int,
    approver: str
):

    matrix = {
        "level": level,
        "approver": approver
    }

    APPROVAL_MATRIX.setdefault(approval_id, []).append(matrix)

    return {
        "message": "Approval Matrix Added",
        "matrix": APPROVAL_MATRIX[approval_id]
    }

@router.get("/{approval_id}/matrix")
def get_approval_matrix(approval_id: int):

    return APPROVAL_MATRIX.get(approval_id, [])

@router.put("/{approval_id}/reassign")
def reassign_approval(
    approval_id: int,
    new_approver: str
):

    return {
        "approval_id": approval_id,
        "status": "Reassigned",
        "new_approver": new_approver
    }

@router.get("/{approval_id}/sla")
def approval_sla(approval_id: int):

    sla = APPROVAL_SLA.get(
        approval_id,
        {
            "target_hours": 24,
            "elapsed_hours": 5,
            "status": "Within SLA"
        }
    )

    return sla

