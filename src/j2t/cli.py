from pathlib import Path
from typing import Annotated

import typer

from j2t.file import read_json
from j2t.generators.go import generate as go_generate
from j2t.generators.pydantic import generate as pydantic_generate
from j2t.generators.rust import generate as rust_generate
from j2t.generators.ts import generate as ts_generate
from j2t.infer import infer_type
from j2t.models import Lang

app = typer.Typer()


@app.command()
def main(
    file: Annotated[Path, typer.Option("-f", "--file")],
    lang: Annotated[Lang, typer.Option("-l", "--language")],
):
    data = read_json(file)

    types = infer_type(data)

    generated: str

    if lang == Lang.TS:
        generated = ts_generate(types)
        file.with_suffix(".ts").write_text(generated, encoding="utf-8")

    elif lang == Lang.PYDANTIC:
        generated = pydantic_generate(types)
        file.with_suffix(".py").write_text(generated, encoding="utf-8")

    elif lang == Lang.RUST:
        generated = rust_generate(types)
        file.with_suffix(".rs").write_text(generated, encoding="utf-8")

    elif lang == Lang.GO:
        generated = go_generate(types)
        file.with_suffix(".go").write_text(generated, encoding="utf-8")
