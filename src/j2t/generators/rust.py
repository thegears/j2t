from j2t.models import Array, Object, Type

RUST_MAP = {
    "string": "String",
    "integer": "i64",
    "float": "f64",
    "boolean": "bool",
    "null": "Option<()>",
    "any": "serde_json::Value",
}


def convert(types: Type, struct_name: str = "Root") -> list[str]:
    structs: list[str] = []

    def resolve(node: Type, field_name: str) -> str:
        match node:
            case Object(properties):
                sname = field_name.capitalize()
                lines = [
                    "#[derive(Debug, Clone, Serialize, Deserialize)]",
                    f"pub struct {sname} {{",
                ]
                for k, v in properties.items():
                    lines.append(f"    pub {k}: {resolve(v, k)},")
                lines.append("}")
                structs.append("\n".join(lines))
                return sname
            case Array(items):
                return f"Vec<{resolve(items, field_name)}>"
            case str():
                return RUST_MAP.get(node, "serde_json::Value")

    resolve(types, struct_name)
    return structs


def generate(types: Type) -> str:
    header = "use serde::{Deserialize, Serialize};\n\n"
    structs = convert(types)
    return header + "\n\n".join(structs) + "\n"
