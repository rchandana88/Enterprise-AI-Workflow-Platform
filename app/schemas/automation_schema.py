from pydantic import BaseModel

class AutomationCreate(BaseModel):
    job_name:str
    trigger_type:str
    schedule:str
    condition:str
