import json
import re
from datetime import datetime
from pathlib import Path

import click


def matching_notes(notes_directory: Path, pattern: str) -> list[Path]:
    """Return note files in the notes directory whose name matches a glob pattern."""
    if not pattern.endswith(".txt"):
        pattern += ".txt"
    return sorted(notes_directory.glob(pattern))


@click.command()
@click.argument("pattern")
@click.option("--start", default=0, help="Start index for the notes (inclusive)")
@click.option("--end", default=10, help="End index for the notes (exclusive)")
@click.option("--content", help="Content of the notes", default="")
@click.option("--tags", help="Comma-separated list of tags", default="")
@click.pass_context
def create(
    ctx: click.Context, pattern: str, start: int, end: int, content: str, tags: str
):
    """Create multiple notes from a pattern.

    Use {} in PATTERN to place the index, e.g. 'note_{}'.
    Without {}, the index is appended to the end.
    """
    notes_directory: Path = ctx.obj["notes_directory"]

    for i in range(start, end):
        title = pattern.format(i) if "{}" in pattern else f"{pattern}{i}"
        note_path = notes_directory / f"{title}.txt"
        if note_path.exists():
            click.echo(f"Note '{title}' already exists. Skipping.")
            continue

        note_data = {
            "content": content,
            "tags": tags.split(",") if tags else [],
            "created_at": datetime.now().isoformat(),
        }
        note_path.write_text(json.dumps(note_data))
        click.echo(f"Note '{title}' created.")


@click.command()
@click.argument("pattern")
@click.pass_context
def delete(ctx: click.Context, pattern: str):
    """Delete notes matching a glob pattern."""
    notes = matching_notes(ctx.obj["notes_directory"], pattern)
    if not notes:
        click.echo(f"No notes match '{pattern}'.")
        return

    for note_path in notes:
        note_path.unlink()
        click.echo(f"Note '{note_path.stem}' deleted.")


@click.command()
@click.argument("pattern")
@click.option("--content", required=True, help="New content of the notes")
@click.pass_context
def update(ctx: click.Context, pattern: str, content: str):
    """Update notes matching a glob pattern."""
    notes = matching_notes(ctx.obj["notes_directory"], pattern)
    if not notes:
        click.echo(f"No notes match '{pattern}'.")
        return

    for note_path in notes:
        note_data = json.loads(note_path.read_text())
        note_data["content"] = content
        note_data["updated_at"] = datetime.now().isoformat()
        note_path.write_text(json.dumps(note_data))
        click.echo(f"Note '{note_path.stem}' updated.")


def _split_words(s: str) -> list[str]:
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", s)
    return [w for w in re.split(r"[\s_\-]+", s) if w]


def to_snake_case(s: str) -> str:
    return "_".join(w.lower() for w in _split_words(s))


def to_kebab_case(s: str) -> str:
    return "-".join(w.lower() for w in _split_words(s))


def to_camel_case(s: str) -> str:
    words = _split_words(s)
    if not words:
        return s
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])


def to_pascal_case(s: str) -> str:
    return "".join(w.capitalize() for w in _split_words(s))


NAMING_CONVENTIONS = {
    "snake_case": to_snake_case,
    "kebab_case": to_kebab_case,
    "camel_case": to_camel_case,
    "pascal_case": to_pascal_case,
}


@click.command()
@click.argument("from_pattern")
@click.argument(
    "naming_convention",
    type=click.Choice(list(NAMING_CONVENTIONS.keys())),
    default="snake_case",
)
@click.pass_context
def rename(ctx: click.Context, from_pattern: str, naming_convention: str):
    """Rename notes matching a glob pattern to a naming convention."""
    notes_directory: Path = ctx.obj["notes_directory"]
    convert = NAMING_CONVENTIONS[naming_convention]

    for note_path in matching_notes(notes_directory, from_pattern):
        new_name = convert(note_path.stem)
        if new_name == note_path.stem:
            continue
        new_path = notes_directory / f"{new_name}.txt"
        if new_path.exists():
            click.echo(f"Note '{new_name}' already exists. Skipping '{note_path.stem}'.")
            continue
        note_path.rename(new_path)
        click.echo(f"Note '{note_path.stem}' renamed to '{new_name}'.")
