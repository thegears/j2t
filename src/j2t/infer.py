from typing import Any

from j2t.models import Array, Object, Type


def infer_type(value: Any) -> Type:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        if not value:
            return Array(items="null")
        return Array(items=infer_type(value[0]))
    if isinstance(value, dict):
        return Object(properties={k: infer_type(v) for k, v in value.items()})

    return "any"
