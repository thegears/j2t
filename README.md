# j2t

A lightweight CLI tool that converts JSON files into strongly-typed definitions for **TypeScript**, **Pydantic**, **Rust**, and **Go**.

## Installation

Install globally with `uv`:

```bash
uv tool install git+[https://github.com/thegears/j2t](https://github.com/thegears/j2t)
```

Or run locally in editable mode:

```bash
git clone [https://github.com/thegears/j2t.git](https://github.com/thegears/j2t.git)
cd j2t
uv tool install -e .
```

## Usage

```bash
j2t -f <path> -l <ts|pydantic|rust|go>
```

### Options

| Option       | Short | Description                                                         |
| ------------ | ----- | ------------------------------------------------------------------- |
| `--file`     | `-f`  | Path to the input JSON file _(required)_                            |
| `--language` | `-l`  | Target output language: `ts`, `pydantic`, `rust`, `go` _(required)_ |
| `--help`     |       | Show help message and exit                                          |

## Example

**Input (`user.json`)**

```json
{
  "name": "Semih",
  "age": 21,
  "skills": ["py", "rs"],
  "detail": {
    "country": "Tr"
  }
}
```

**Command**

```bash
j2t -f user.json -l pydantic
```

**Output (`user.py`)**

```python
from typing import Any
from pydantic import BaseModel

class Detail(BaseModel):
    country: str

class Root(BaseModel):
    name: str
    age: int
    skills: list[str]
    detail: Detail
```

## Supported Languages

- `ts` — TypeScript interfaces
- `pydantic` — Python Pydantic models
- `rust` — Rust structs with `serde` derives
- `go` — Go structs with JSON tags

## License

MIT
