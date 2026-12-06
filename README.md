# notes

A small command-line tool for taking notes. Each note is a JSON file stored in a notes folder (by default `~/.notes`), with content, tags and timestamps.

## Built with

| Tool | Used for |
| --- | --- |
| [Python](https://www.python.org/) 3.10+ | The language the whole tool is written in |
| [Click](https://click.palletsprojects.com/) 8.5 | Commands, options, argument parsing, prompts and `--help` output |
| [Poetry](https://python-poetry.org/) (with `poetry-core`) | Dependency management, packaging and the `notes` command entry point |
| Python standard library: `json`, `pathlib`, `datetime`, `re` | Saving notes as JSON, working with files and folders, timestamps, and converting names between cases |

## Requirements

- Python 3.10 or newer
- [Poetry](https://python-poetry.org/) (or plain `pip`)

## Installation

```bash
git clone <this repo>
cd Task-Tracker
poetry install
```

This installs the `notes` command into the Poetry environment. Run it with `poetry run notes ...`, or open a shell in the environment first with `poetry shell` (Poetry 1.x) or `eval $(poetry env activate)` (Poetry 2.x).

Without Poetry:

```bash
pip install .
```

You can also run it straight from the source folder with `python notes.py ...`.

## Usage

```bash
notes --help
notes <command> --help
```

### Working with single notes

| Command | What it does |
| --- | --- |
| `notes create TITLE [--content TEXT] [--tags a,b]` | Create a note. Prompts for content if `--content` is left out. |
| `notes read TITLE` | Print a note's tags, timestamps and content. |
| `notes update TITLE [--content TEXT] [--tags a,b]` | Change a note's content and/or tags. |
| `notes delete TITLE` | Delete a note. |
| `notes show [--tag TAG] [--keyword WORD]` | List notes, optionally filtered by tag or by a word in the content. |

```bash
notes create groceries --content "milk, eggs" --tags shopping,home
notes show --tag shopping
notes read groceries
notes update groceries --content "milk, eggs, bread"
notes delete groceries
```

### Bulk operations

Bulk commands match note names with glob patterns (`*`, `?`, `[abc]`) inside the notes folder. You don't need to add `.txt`. Quote the pattern so your shell doesn't expand it.

| Command | What it does |
| --- | --- |
| `notes bulk create PATTERN [--start N] [--end N] [--content TEXT] [--tags a,b]` | Create numbered notes. `{}` in the pattern marks where the number goes; without it the number is added to the end. `--start` is inclusive and `--end` is exclusive (defaults 0 and 10). |
| `notes bulk update PATTERN --content TEXT` | Replace the content of every matching note. |
| `notes bulk delete PATTERN` | Delete every matching note. |
| `notes bulk rename PATTERN [snake_case\|kebab_case\|camel_case\|pascal_case]` | Rename matching notes to a naming convention (default `snake_case`). A note is skipped if the new name is already taken. |

```bash
notes bulk create "day_{}" --start 1 --end 8 --tags journal   # day_1 ... day_7
notes bulk update "day_*" --content "TODO"
notes bulk rename "day_*" pascal_case                          # Day1 ... Day7
notes bulk delete "Day*"
```

### Configuration

Settings are kept in `~/.config/notes/config.json`.

| Command | What it does |
| --- | --- |
| `notes config create` | Write a config file with the default settings. |
| `notes config show` | Show the current notes folder. |
| `notes config update --notes-dir PATH` | Store notes in a different, existing folder. |

The notes folder is created automatically if it doesn't exist.

## Note format

Each note is saved as `<title>.txt` containing JSON:

```json
{
  "content": "milk, eggs",
  "tags": ["shopping", "home"],
  "created_at": "2026-12-06T14:32:50.962210",
  "updated_at": "2026-12-06T15:01:12.004512"
}
```

`updated_at` appears after a note has been updated.

## Project layout

| File | Purpose |
| --- | --- |
| `notes.py` | CLI entry point, command groups and `config` commands |
| `crud.py` | Single-note commands: create, read, update, delete, show |
| `bulk_crud.py` | Bulk commands and naming-convention helpers |
| `config.py` | Loading and saving the config file |

## License

MIT
