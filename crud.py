import json
from datetime import datetime

import click


@click.command()
@click.argument("title")
@click.option("--content", prompt=True, help="Content of the note")
@click.option("--tags", help="Comma-separated list of tags")
@click.pass_context
def create(ctx: click.Context, title: str, content: str, tags: str):
    """Create a new note."""
    note_path = ctx.obj["notes_directory"] / f"{title}.txt"

    if note_path.exists():
        raise click.ClickException(f"Note with title '{title}' already exists.")

    note_data = {
        "content": content,
        "tags": tags.split(",") if tags else [],
        "created_at": datetime.now().isoformat(),
    }
    note_path.write_text(json.dumps(note_data))
    click.echo(f"Note '{title}' created.")


@click.command()
@click.argument("title")
@click.pass_context
def read(ctx: click.Context, title: str):
    """Read a note."""
    note_path = ctx.obj["notes_directory"] / f"{title}.txt"
    if not note_path.exists():
        raise click.ClickException(f"Note with title '{title}' does not exist.")

    note_data = json.loads(note_path.read_text())
    click.echo(f"Title: {title}")
    click.echo(f"Tags: {', '.join(note_data['tags'])}")
    click.echo(f"Created At: {note_data['created_at']}")
    if "updated_at" in note_data:
        click.echo(f"Updated At: {note_data['updated_at']}")
    click.echo(f"Content:\n{note_data['content']}")


@click.command()
@click.argument("title")
@click.option("--content", help="New content of the note")
@click.option("--tags", help="Comma-separated list of new tags")
@click.pass_context
def update(ctx: click.Context, title: str, content: str, tags: str):
    """Update a note."""
    note_path = ctx.obj["notes_directory"] / f"{title}.txt"
    if not note_path.exists():
        raise click.ClickException(f"Note with title '{title}' does not exist.")

    note_data = json.loads(note_path.read_text())
    if content is not None:
        note_data["content"] = content
    if tags is not None:
        note_data["tags"] = tags.split(",") if tags else []
    note_data["updated_at"] = datetime.now().isoformat()

    note_path.write_text(json.dumps(note_data))
    click.echo(f"Note '{title}' updated.")


@click.command()
@click.argument("title")
@click.pass_context
def delete(ctx: click.Context, title: str):
    """Delete a note."""
    note_path = ctx.obj["notes_directory"] / f"{title}.txt"
    if not note_path.exists():
        raise click.ClickException(f"Note with title '{title}' does not exist.")

    note_path.unlink()
    click.echo(f"Note '{title}' deleted.")


@click.command()
@click.option("--tag", help="Filter notes by tag")
@click.option("--keyword", help="Search notes by keyword")
@click.pass_context
def show(ctx: click.Context, tag: str, keyword: str):
    """List notes, optionally filtered by tag or keyword."""
    notes_directory = ctx.obj["notes_directory"]
    results: list[str] = []

    for note_path in sorted(notes_directory.glob("*.txt")):
        note_data = json.loads(note_path.read_text())
        if tag and tag not in note_data["tags"]:
            continue
        if keyword and keyword not in note_data["content"]:
            continue
        results.append(note_path.stem)

    click.echo("Notes:")
    for result in results:
        click.echo(f"- {result}")
