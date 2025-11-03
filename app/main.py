from fastapi import FastAPI
from app.routes.validate import router as validate_router
from app.core.logging_conf import setup_logging

setup_logging()
app = FastAPI(title="Config Validator API", version="0.1.0")

app.include_router(validate_router, prefix="/api")
