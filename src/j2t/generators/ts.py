from j2t.models import Array, Object, Type

ts = {
    "string": "string",
    "integer": "number",
    "float": "number",
    "boolean": "boolean",
    "null": "null",
    "any": "any",
}


def generate(types: Type):

    match types:
        case Object(properties):
            object_types = {}

            for k, v in properties.items():
                object_types[k] = generate(v)

            return object_types

        case Array(items):
            return f"{generate(items)}[]"
        case str():
            return ts[types]
