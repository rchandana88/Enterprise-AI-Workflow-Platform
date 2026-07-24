from app.feature_flags import FEATURE_FLAGS

from app.config import settings
from app.routers.tenant import router as tenant_router


from fastapi import FastAPI

from app.database import Base, engine

# Import models BEFORE create_all()
from app.config import settings
from app.models.company import Company
from app.models.user import User
from app.models.workflow import Workflow
from app.routers.workflow import router as workflow_router
from app.models.rule import Rule
from app.routers.rule import router as rule_router
from app.models.form import Form
from app.routers.form import router as form_router
from app.models.approval import Approval
from app.routers.approval import router as approval_router
from app.models.automation import Automation
from app.routers.automation import router as automation_router
from app.environment import ENVIRONMENT
from app.plugins import PLUGINS
from app.service_registry import SERVICES

Base.metadata.create_all(bind=engine)

from app.routers.user import router as user_router

app = FastAPI(
    title="Enterprise AI Workflow & Automation Platform",
    version="1.0.0"
)
@app.get("/config")
def get_config():
    return {
        "application": settings.APP_NAME,
        "version": settings.VERSION,
        "debug": settings.DEBUG
    }


@app.get("/feature-flags")
def feature_flags():
    return FEATURE_FLAGS


@app.get("/environment")
def environment():
    return ENVIRONMENT

@app.get("/plugins")
def get_plugins():
    return PLUGINS

@app.get("/services")
def get_services():
    return SERVICES

@app.get("/config/validate")
def validate_config():
    return {
        "application": settings.APP_NAME,
        "version": settings.VERSION,
        "debug": settings.DEBUG,
        "configuration": "Valid"
    }

app.include_router(user_router)
app.include_router(tenant_router)
app.include_router(workflow_router)
app.include_router(rule_router)
app.include_router(form_router)
app.include_router(approval_router)
app.include_router(automation_router)
@app.get("/")
def home():
    return {"message": "Enterprise AI Workflow & Automation Platform"}
