from pathlib import Path
from typing import Annotated

import typer

from j2t.file import read_json
from j2t.generators.ts import generate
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

    if lang == Lang.TS:
        print(generate(types))
