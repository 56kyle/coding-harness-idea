"""Command-line interface."""

import typer


app: typer.Typer = typer.Typer()


@app.command(name="coding-harness-idea")
def main() -> None:
    """Coding Harness Idea."""


if __name__ == "__main__":
    app()  # pragma: no cover
