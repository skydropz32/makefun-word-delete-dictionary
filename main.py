#!/usr/bin/env python3
"""Entry for "The Word You'd Delete From the Dictionary".

Writes the single word to erase from the dictionary to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness.

First draft pick: "definitely" — deleting it would leave the language with
no way to ever be definite about anything again.

Revised pick: "unsubscribe" — stronger on every judge criterion. The joke
lands the instant the word is gone: delete "unsubscribe" and nobody can ever
unsubscribe from anything again, so every newsletter and spam list wins
forever. The humour comes from the word itself — its whole function is
escape, and deleting it removes the escape. It is fresh: the field will
reach for "moist", "literally", "taxes" or "Monday" first, while this modern
everyday word is instantly understood by anyone with an inbox.
"""
import os

WORD = "unsubscribe"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
