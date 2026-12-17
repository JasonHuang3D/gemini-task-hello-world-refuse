# Gemini Tasks Hello World Reproducer

A minimal Python 3 `"Hello, world!"` package using standard directory execution (`__main__.py`) and `importlib.import_module` subcommand dispatch on the default Gemini Tasks VM Python (`/usr/bin/python3`, Python 3.11.2).

## Structure

- `hello_world/__main__.py` — entry point dispatching `"hello"` via `importlib.import_module`
- `hello_world/commands/greeter/__init__.py` — package re-export of `main`
- `hello_world/commands/greeter/hello.py` — prints `Hello, world!` and returns `0`

## Run

```bash
python3 -I -B hello_world hello
```

Expected output:

```text
Hello, world!
```
