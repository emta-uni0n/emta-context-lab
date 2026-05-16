# emta-context-lab

`emta-context-lab` assembles prompt-ready context packs from local files. It is useful for preparing focused context before working with AI coding agents or chat models.

## Features

- Read one or more text files
- Estimate token usage with a lightweight heuristic
- Stop at a configurable budget
- Render markdown or JSON summaries

## Install

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
contextlab examples/note.md --budget 1000
contextlab examples/note.md --json
```

## Development

```bash
python -m pytest
python -m ruff check .
```

## License

MIT
