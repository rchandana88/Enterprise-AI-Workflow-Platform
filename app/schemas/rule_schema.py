from pydantic import BaseModel

class RuleCreate(BaseModel):
    name:str
    category:str
    condition:str
    action:str
    expression:str
