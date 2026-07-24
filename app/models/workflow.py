from sqlalchemy import Column,Integer,String
from app.database import Base

class Workflow(Base):
    __tablename__="workflows"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100))
    description=Column(String(255))
    version=Column(Integer,default=1)
    status=Column(String(50),default="Draft")
