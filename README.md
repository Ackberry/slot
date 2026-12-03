# Slot

Slot is a Python learning project for email classification with TypeSafe Jev. Initial experiments use synthetic emails.

## Set up the local environment

Slot requires Python 3.14 or later and [uv](https://docs.astral.sh/uv/getting-started/installation/). From the repository root, run:

```sh
uv sync --locked
uv run --locked python --version
```

`uv sync --locked` uses `uv.lock` to install the project's dependencies into the local `.venv/`. `uv run` runs commands in that environment without requiring shell activation.

[.env.example](.env.example) lists the variable needed for TypeSafe authentication. Keep real keys in local configuration. Authentication setup is tracked in [issue #2](https://github.com/Ackberry/slot/issues/2).
