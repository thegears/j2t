from j2t.models import Array, Object, Type

TS_MAP = {
    "string": "string",
    "integer": "number",
    "float": "number",
    "boolean": "boolean",
    "null": "null",
    "any": "any",
}


def convert(types: Type):

    match types:
        case Object(properties):
            object_types = {}

            for k, v in properties.items():
                object_types[k] = convert(v)

            return object_types

        case Array(items):
            return f"{convert(items)}[]"
        case str():
            return TS_MAP[types]


def generate(types: Type):
    return f"export interface Root {convert(types)}\n"
