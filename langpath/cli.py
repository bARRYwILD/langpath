import typer
from langpath.navigator import Navigator

app = typer.Typer()
navigator = Navigator()

@app.command()
def explore(prompt: str):
    """
    Use language-guided navigation to find a file or function in the codebase.
    """
    path = navigator.search(prompt)
    if path:
        typer.echo(f"✅ Found: {path}")
    else:
        typer.echo("❌ No match found.")
