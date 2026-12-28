from dataclasses import dataclass
from enum import Enum


class Lang(str, Enum):
    TS = "ts"
    PYDANTIC = "pydantic"
    RUST = "rust"


@dataclass
class Array:
    items: Type


@dataclass
class Object:
    properties: dict[str, Type]


Type = str | Array | Object
