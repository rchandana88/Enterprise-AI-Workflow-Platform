from sqlalchemy import Column, Integer, String
from app.database import Base

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(100), unique=True)
    domain = Column(String(100))
    logo = Column(String(255))
    theme = Column(String(50), default="Light")
    billing_plan = Column(String(50), default="Basic")
    max_users = Column(Integer, default=10)
    max_workflows = Column(Integer, default=20)
    status = Column(String(30), default="Active")
