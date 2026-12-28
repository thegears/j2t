from j2t.models import Array, Object, Type

GO_MAP = {
    "string": "string",
    "integer": "int64",
    "float": "float64",
    "boolean": "bool",
    "null": "any",
    "any": "any",
}


def convert(types: Type, struct_name: str = "Root") -> list[str]:
    structs: list[str] = []

    def resolve(node: Type, field_name: str) -> str:
        match node:
            case Object(properties):
                sname = field_name.capitalize()
                lines = [f"type {sname} struct {{"]
                for k, v in properties.items():
                    go_field = k[0].upper() + k[1:]
                    lines.append(f'\t{go_field} {resolve(v, k)} `json:"{k}"`')
                lines.append("}")
                structs.append("\n".join(lines))
                return sname
            case Array(items):
                return f"[]{resolve(items, field_name)}"
            case str():
                return GO_MAP.get(node, "any")

    resolve(types, struct_name)
    return structs


def generate(types: Type) -> str:
    header = "package main\n\n"
    structs = convert(types)
    return header + "\n\n".join(structs) + "\n"
