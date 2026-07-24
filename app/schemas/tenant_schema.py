from pydantic import BaseModel

class TenantCreate(BaseModel):
    company_name: str
    domain: str
    logo: str
    theme: str
