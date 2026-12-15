from pathlib import Path

from pflmake.config import load_config, write_config
import pflmake.console as console

Answers = dict[str, str]


def ask(name: str, default: str | None) -> str:
    suffix = f" [{default}]" if default is not None else ""
    while True:
        value = input(f"Enter the value for '{name}'{suffix}: ").strip()
        if value:
            return value
        if default is not None:
            return default


def collect_answers(placeholders: list[str], saved: Answers, ask_all: bool) -> Answers:
    names_to_ask = (
        placeholders if ask_all else [n for n in placeholders if n not in saved]
    )
    new = {name: ask(name, saved.get(name)) for name in names_to_ask}
    merged = saved | new
    return {name: merged[name] for name in placeholders}


def print_reused(answers: Answers, saved: Answers) -> None:
    reused = [name for name in answers if saved.get(name) == answers[name]]
    
    if not reused:
        return
    
    console.info("Using saved values:")
    for name in reused:
        console.info(f"    - {name}: {answers[name]}")


def resolve_answers(
    class_dir: Path, placeholders: list[str], ask_all: bool = False
) -> Answers:
    saved = load_config(class_dir)
    answers = collect_answers(placeholders, saved, ask_all)

    print_reused(answers, saved)

    if answers != saved:
        write_config(class_dir, answers)

    return answers
