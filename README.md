# Slot

Slot is a Python learning project for email classification with TypeSafe Jev. Initial experiments use synthetic emails.

## Set up the local environment

From the repository root, use Python 3.10 or later. On macOS, Linux, or Windows with WSL, run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

Run `deactivate` to leave the virtual environment.

[.env.example](.env.example) lists the variable needed for TypeSafe authentication. Keep real keys in local configuration. Authentication setup is tracked in [issue #2](https://github.com/Ackberry/slot/issues/2).
