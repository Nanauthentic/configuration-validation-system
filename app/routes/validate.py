from fastapi import APIRouter, HTTPException
from app.schemas import ValidateRequest, ValidateResponse, Violation
from app.validators import validate_config

router = APIRouter(tags=["Validation"])

@router.post("/validate", response_model=ValidateResponse)
def validate(req: ValidateRequest):
    """Validate a configuration payload using built-in 'default' rules.

    Returns whether it is valid and a list of violations (path+message).
    """
    violations = validate_config(req.schemaKey, req.config)
    return ValidateResponse(valid=len(violations) == 0, violations=violations)
