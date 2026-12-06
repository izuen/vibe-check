"""Vibe Check entry — one funny line about the vibe this codebase gives off."""
from os import environ
from pathlib import Path

# Cap is 199 characters, counted on the str itself.

ENTRY = "My codebase gives off the vibe of a house where every drawer is labelled misc: five frameworks, one function called do_stuff_final_FINAL, and comments apologizing to a future me who never arrives."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 199:
        raise ValueError(f"entry length {len(text)} is outside 1..199")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
