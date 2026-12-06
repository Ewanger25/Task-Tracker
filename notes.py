from pathlib import Path

import click

import bulk_crud
import crud
from config import CONFIG_FILE, DEFAULT_NOTES_DIR, load_config, save_config


@click.group()
@click.version_option(package_name="notes")
@click.pass_context
def cli(ctx: click.Context):
    """A simple note-taking application."""
    config = load_config()
    notes_directory = Path(config.get("notes_dir", str(DEFAULT_NOTES_DIR))).expanduser()
    notes_directory.mkdir(parents=True, exist_ok=True)

    ctx.ensure_object(dict)
    ctx.obj["config"] = config
    ctx.obj["notes_directory"] = notes_directory


@cli.group()
def bulk():
    """Bulk operations on notes."""


@cli.group(name="config")
def config_group():
    """Configuration options."""


@config_group.command(name="create")
def config_create():
    """Create a new configuration."""
    save_config(load_config())
    click.echo(f"Configuration created at {CONFIG_FILE}.")


@config_group.command(name="show")
def config_show():
    """Show the current configuration."""
    if not CONFIG_FILE.exists():
        click.echo("No configuration found.")
        return

    config = load_config()
    click.echo(f"Notes directory: {config.get('notes_dir', DEFAULT_NOTES_DIR)}")


@config_group.command(name="update")
@click.option(
    "--notes-dir",
    "-n",
    required=True,
    type=click.Path(exists=True, file_okay=False),
    help="Directory to store notes in",
)
def config_update(notes_dir: str):
    """Set the notes directory."""
    config = load_config()
    config["notes_dir"] = str(Path(notes_dir).resolve())
    save_config(config)
    click.echo(f"Notes directory set to '{config['notes_dir']}'.")


bulk.add_command(bulk_crud.create)
bulk.add_command(bulk_crud.delete)
bulk.add_command(bulk_crud.update)
bulk.add_command(bulk_crud.rename)

cli.add_command(crud.create)
cli.add_command(crud.read)
cli.add_command(crud.update)
cli.add_command(crud.delete)
cli.add_command(crud.show)


if __name__ == "__main__":
    cli()
