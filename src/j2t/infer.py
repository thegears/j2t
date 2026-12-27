from typing import Any


def infer_type(value: Any) -> dict[str, Any]:
    if value is None:
        return {"type": "null"}
    if isinstance(value, bool):
        return {"type": "boolean"}
    if isinstance(value, int):
        return {"type": "integer"}
    if isinstance(value, float):
        return {"type": "number"}
    if isinstance(value, str):
        return {"type": "string"}
    if isinstance(value, list):
        if not value:
            return {"type": "array", "items": {"type": "any"}}
        return {"type": "array", "items": infer_type(value[0])}
    if isinstance(value, dict):
        return {
            "type": "object",
            "properties": {k: infer_type(v) for k, v in value.items()},
        }
    return {"type": "any"}