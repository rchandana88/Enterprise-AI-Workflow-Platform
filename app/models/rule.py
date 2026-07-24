from sqlalchemy import Column,Integer,String
from app.database import Base

class Rule(Base):
    __tablename__="rules"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100))
    category=Column(String(100))
    condition=Column(String(255))
    action=Column(String(255))
    expression=Column(String(255))
    version=Column(Integer,default=1)
    status=Column(String(50),default="Active")
