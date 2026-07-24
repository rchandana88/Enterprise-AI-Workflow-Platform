from sqlalchemy import Column,Integer,String
from app.database import Base

class Approval(Base):
    __tablename__="approvals"

    id=Column(Integer,primary_key=True,index=True)
    workflow_name=Column(String(100))
    requester=Column(String(100))
    approver=Column(String(100))
    level=Column(Integer)
    status=Column(String(50),default="Pending")
    sla=Column(String(50))
    remarks=Column(String(255))
