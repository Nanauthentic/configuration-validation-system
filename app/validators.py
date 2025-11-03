from typing import Any, Dict, List
from app.schemas import Violation

def _is_non_empty_str(value: Any) -> bool:
    return isinstance(value, str) and len(value.strip()) > 0

def _is_port_valid(value: Any) -> bool:
    return isinstance(value, int) and 1024 <= value <= 65535

def _is_service_name_valid(value: Any) -> bool:
    return isinstance(value, str) and 1 <= len(value) <= 32

def _is_replicas_valid(value: Any) -> bool:
    return isinstance(value, int) and 1 <= value <= 10

def validate_config(schema_key: str, config: Dict[str, Any]) -> List[Violation]:
    violations: List[Violation] = []

    if schema_key != "default":
        violations.append(Violation(path="schemaKey", message="unsupported schema"))
        return violations

    db = config.get("database")
    if not isinstance(db, dict):
        violations.append(Violation(path="database", message="is required and must be an object"))
    else:
        host = db.get("host")
        if not _is_non_empty_str(host):
            violations.append(Violation(path="database.host", message="is required and must be non-empty string"))
        port = db.get("port")
        if not _is_port_valid(port):
            violations.append(Violation(path="database.port", message="must be integer in [1024, 65535]"))

    svc = config.get("service")
    if svc is not None:
        if not isinstance(svc, dict):
            violations.append(Violation(path="service", message="must be an object"))
        else:
            name = svc.get("name")
            if not _is_service_name_valid(name):
                violations.append(Violation(path="service.name", message="is required and must be 1-32 characters"))
            replicas = svc.get("replicas")
            if replicas is not None and not _is_replicas_valid(replicas):
                violations.append(Violation(path="service.replicas", message="must be integer in [1, 10]"))

    return violations