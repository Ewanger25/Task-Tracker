import click 
import crud
from pathlib import Path
from config import load_config, DEFAULT_NOTES_DIR


@click.group()
@click.version()
@click.pass_Context():


def cli(ctx: click.Context):
    config = load_config()

    notes_directory = config.get("notes_dir", str(DEFAULT_NOTES_DIR))

    if not os.path.exists(notes_directory):
        os.makedirs(notes_directory)

    
cli.add_command(crud.create)
cli.add_command(crud.read)
cli.add_command(crud.update)
cli.add_command(crud.delete)


