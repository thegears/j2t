from pathlib import Path
from typing import Annotated

import typer

from j2t.models import Lang

app = typer.Typer()


@app.command()
def main(
    file: Annotated[Path, typer.Option("-f", "--file")],
    lang: Annotated[Lang, typer.Option("-l", "--language")],
):
    print(f"{file} {lang}")
