import io
import os
import sys
from typing import TextIO

from colorama import just_fix_windows_console, Fore, Style

just_fix_windows_console()

if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(encoding="utf-8")

if isinstance(sys.stderr, io.TextIOWrapper):
    sys.stderr.reconfigure(encoding="utf-8")


def supports_color(stream: TextIO) -> bool:
    return not os.environ.get("NO_COLOR") and stream.isatty()


def cprint(text: str, color: str = "", file: TextIO | None = None) -> None:
    if file is None:
        file = sys.stdout

    if supports_color(file):
        print(f"{color}{text}{Style.RESET_ALL}", file=file)
    else:
        print(text, file=file)


def error(message: str) -> None:
    cprint(f"Error: {message}", Fore.RED, sys.stderr)


def warn(message: str) -> None:
    cprint(f"Warning: {message}", Fore.YELLOW, sys.stderr)


def info(message: str) -> None:
    cprint(message)


def success(message: str) -> None:
    cprint(message, Fore.GREEN)
