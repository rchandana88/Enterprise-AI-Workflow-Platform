from pydantic import BaseModel

class ApprovalCreate(BaseModel):
    workflow_name:str
    requester:str
    approver:str
    level:int
    sla:str
    remarks:str
