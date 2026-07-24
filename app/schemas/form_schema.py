from pydantic import BaseModel

class FormCreate(BaseModel):
    name:str
    section:str
    component:str
    validation_rule:str
    conditional_field:str
    attachment:str
    template:str
