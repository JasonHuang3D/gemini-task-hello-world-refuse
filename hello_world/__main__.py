import importlib
import sys

COMMANDS = {
    "hello": "greeter:main",
}


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in COMMANDS:
        print("Usage: python3 -I -B hello_world hello")
        return 2
    module_name, func_name = COMMANDS[argv[0]].split(":")
    module = importlib.import_module(f"commands.{module_name}")
    run = getattr(module, func_name)
    return run()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
