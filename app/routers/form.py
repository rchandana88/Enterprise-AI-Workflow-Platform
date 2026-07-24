from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.form import Form
from app.schemas.form_schema import FormCreate
from app.dependencies import require_role
from app.models.form_extras import (
    FORM_SECTIONS,
    FORM_COMPONENTS,
    FORM_VALIDATIONS,
    FORM_CONDITIONS,
    FORM_ATTACHMENTS,
    FORM_TEMPLATES
)
router=APIRouter(
    prefix="/forms",
    tags=["Form Builder"]
)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_form(
    form:FormCreate,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):

    new_form=Form(
        name=form.name,
        section=form.section,
        component=form.component,
        validation_rule=form.validation_rule,
        conditional_field=form.conditional_field,
        attachment=form.attachment,
        template=form.template
    )

    db.add(new_form)
    db.commit()
    db.refresh(new_form)

    return {"message":"Form Created Successfully"}


@router.get("/")
def get_forms(
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return db.query(Form).all()


@router.put("/{form_id}/draft")
def save_draft(
    form_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):
    form=db.query(Form).filter(Form.id==form_id).first()

    if not form:
        raise HTTPException(404,"Form Not Found")

    form.status="Draft"
    db.commit()

    return {"message":"Draft Saved"}


@router.put("/{form_id}/publish")
def publish_form(
    form_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):
    form=db.query(Form).filter(Form.id==form_id).first()

    if not form:
        raise HTTPException(404,"Form Not Found")

    form.status="Published"
    db.commit()

    return {"message":"Form Published"}


@router.put("/{form_id}/version")
def update_version(
    form_id:int,
    db:Session=Depends(get_db),
    current_user=Depends(require_role(["Admin"]))
):
    form=db.query(Form).filter(Form.id==form_id).first()

    if not form:
        raise HTTPException(404,"Form Not Found")

    form.version+=1
    db.commit()

    return {"message":"Version Updated"}


@router.get("/{form_id}/analytics")
def analytics(
    form_id:int,
    current_user=Depends(require_role(["Admin","Manager"]))
):
    return {
        "form_id":form_id,
        "submissions":25,
        "drafts":5,
        "published":20
    }

@router.get("/{form_id}")
def get_form(form_id: int):
    return {
        "form_id": form_id,
        "title": "Employee Onboarding Form",
        "status": "Published"
    }


@router.put("/{form_id}")
def update_form(form_id: int):
    return {
        "message": "Form Updated",
        "form_id": form_id
    }


@router.delete("/{form_id}")
def delete_form(form_id: int):
    return {
        "message": "Form Deleted",
        "form_id": form_id
    }


@router.get("/{form_id}/preview")
def preview_form(form_id: int):
    return {
        "form_id": form_id,
        "preview": "Form Preview"
    }


@router.post("/{form_id}/submit")
def submit_form(form_id: int):
    return {
        "message": "Form Submitted",
        "form_id": form_id
    }


@router.get("/{form_id}/responses")
def form_responses(form_id: int):
    return {
        "form_id": form_id,
        "responses": 25
    }

@router.post("/{form_id}/sections")
def add_section(form_id: int, section_name: str):

    section = {"name": section_name}

    FORM_SECTIONS.setdefault(form_id, []).append(section)

    return {
        "message": "Section Added Successfully",
        "sections": FORM_SECTIONS[form_id]
    }


@router.get("/{form_id}/sections")
def get_sections(form_id: int):

    return FORM_SECTIONS.get(form_id, [])


@router.post("/{form_id}/components")
def add_component(
    form_id: int,
    component_type: str,
    label: str
):

    component = {
        "type": component_type,
        "label": label
    }

    FORM_COMPONENTS.setdefault(form_id, []).append(component)

    return {
        "message": "Component Added Successfully",
        "components": FORM_COMPONENTS[form_id]
    }


@router.get("/{form_id}/components")
def get_components(form_id: int):

    return FORM_COMPONENTS.get(form_id, [])

@router.post("/{form_id}/validation")
def add_validation(
    form_id: int,
    field: str,
    rule: str
):

    validation = {
        "field": field,
        "rule": rule
    }

    FORM_VALIDATIONS.setdefault(form_id, []).append(validation)

    return {
        "message": "Validation Rule Added",
        "rules": FORM_VALIDATIONS[form_id]
    }


@router.get("/{form_id}/validation")
def get_validation(form_id: int):

    return FORM_VALIDATIONS.get(form_id, [])
@router.post("/{form_id}/conditions")
def add_condition(
    form_id: int,
    field: str,
    condition: str
):

    item = {
        "field": field,
        "condition": condition
    }

    FORM_CONDITIONS.setdefault(form_id, []).append(item)

    return {
        "message": "Condition Added",
        "conditions": FORM_CONDITIONS[form_id]
    }


@router.get("/{form_id}/conditions")
def get_conditions(form_id: int):

    return FORM_CONDITIONS.get(form_id, [])

@router.post("/{form_id}/attachments")
def add_attachment(
    form_id: int,
    file_name: str
):

    attachment = {
        "file": file_name
    }

    FORM_ATTACHMENTS.setdefault(form_id, []).append(attachment)

    return {
        "message": "Attachment Added",
        "attachments": FORM_ATTACHMENTS[form_id]
    }


@router.get("/{form_id}/attachments")
def get_attachments(form_id: int):

    return FORM_ATTACHMENTS.get(form_id, [])

@router.post("/templates")
def create_template(
    name: str,
    description: str
):

    template = {
        "id": len(FORM_TEMPLATES) + 1,
        "name": name,
        "description": description
    }

    FORM_TEMPLATES.append(template)

    return {
        "message": "Template Created",
        "template": template
    }


@router.get("/templates")
def get_templates():

    return FORM_TEMPLATES