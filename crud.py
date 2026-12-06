import click
from datetime import datetime
import json
import os
from file import load, save, exists


@click.command()
@click.argument("title")
@click.option("--content", prompt=True, help ="Content of the note")
@click.option("--tags", help="Comma-separated list of tags")
@click.pass_context
def create(ctx: click.Context, title: str, content:str, tags: str): 
    #create a new note

    notes_directory = ctx.obj["notes_directory"]
    note_name = f"{title}.txt"

    if (notes_directory / note_name).exists():
        click.echo(f"Note with title '{title}' already exists.")
        exit(1)

    note_data = {
        "content": content, 
        "tags": tags.split(",") if tags else [],
        "created_at": datetime.now().isoformat(),
    }
    with open(notes_directory / note_name, "w") as file: 
        json.dump(note_data, file)
    click.echo(f"note '{title}' created.")