from j2t.models import Array, Object, Type

PY_MAP = {
    "string": "str",
    "integer": "int",
    "float": "float",
    "boolean": "bool",
    "null": "None",
    "any": "Any",
}


def convert(types: Type, class_name: str = "Root"):
    classes: list[str] = []

    def resolve(node: Type, field_name: str):
        match node:
            case Object(properties):
                class_name = field_name.capitalize()

                lines = [f"class {class_name}(BaseModel):"]

                for k, v in properties.items():
                    lines.append(f"    {k}: {resolve(v, k)}")

                classes.append("\n".join(lines))
                return class_name
            case Array(items):
                return f"list[{resolve(items, field_name)}]"

            case str():
                return PY_MAP.get(node, "Any")

    resolve(types, class_name)

    return classes


def generate(types: Type):
    header = "from typing import Any\nfrom pydantic import BaseModel\n\n"
    classes = convert(types)

    return header + "\n\n".join(classes)
