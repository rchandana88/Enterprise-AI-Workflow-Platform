import os

ENVIRONMENT = {
    "APP_NAME": os.getenv("APP_NAME", "Enterprise AI Workflow & Automation Platform"),
    "VERSION": os.getenv("VERSION", "1.0.0"),
    "DEBUG": os.getenv("DEBUG", "True"),
    "DATABASE_URL": os.getenv("DATABASE_URL"),
}