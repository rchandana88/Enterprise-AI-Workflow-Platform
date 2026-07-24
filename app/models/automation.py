from sqlalchemy import Column,Integer,String
from app.database import Base

class Automation(Base):
    __tablename__="automations"

    id=Column(Integer,primary_key=True,index=True)
    job_name=Column(String(100))
    trigger_type=Column(String(100))
    schedule=Column(String(100))
    condition=Column(String(255))
    retry_count=Column(Integer,default=3)
    status=Column(String(50),default="Pending")
