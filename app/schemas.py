from pydantic import BaseModel, Field
from typing import Any, Dict, List

class ValidateRequest(BaseModel):
    schemaKey: str = Field(..., description="Which schema/rules to use (e.g., 'default')")
    config: Dict[str, Any] = Field(..., description="Arbitrary configuration payload to validate")

class Violation(BaseModel):
    path: str
    message: str

class ValidateResponse(BaseModel):
    valid: bool
    violations: List[Violation] = []
