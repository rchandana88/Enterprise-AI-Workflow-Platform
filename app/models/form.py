from sqlalchemy import Column,Integer,String
from app.database import Base

class Form(Base):
    __tablename__="forms"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100))
    section=Column(String(100))
    component=Column(String(100))
    validation_rule=Column(String(255))
    conditional_field=Column(String(100))
    attachment=Column(String(255))
    template=Column(String(100))
    status=Column(String(50),default="Draft")
    version=Column(Integer,default=1)
