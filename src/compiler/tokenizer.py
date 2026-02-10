from __future__ import annotations
import re

space = re.compile(r"\s+")
comments = re.compile(r"//[^\n]*|#[^\n]*")
indentity = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
number = re.compile(r"[0-9]+")
op = re.compile(r"==|!=|<=|>=|[+\-*/%=<>]")   # longer ops first, then single-char
punct = re.compile(r"[(){};,]")              # punctuation tokens


def process(pattern: re.Pattern[str],
            source_code: str,
            index: int,
            tokens: list[str],
            append: bool) -> int | None:
    m = pattern.match(source_code, index)
    if not m:
        return None
    if append:
        tokens.append(m.group(0))
    return m.end()

def tokenize(source_code: str) -> list[str]:
    tokens: list[str] = []
    index = 0

    while index < len(source_code):
        new_index = process(space, source_code, index, tokens, append=False)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(comments, source_code, index, tokens, append=False)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(op, source_code, index, tokens, append=True)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(punct, source_code, index, tokens, append=True)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(indentity, source_code, index, tokens, append=True)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(number, source_code, index, tokens, append=True)
        if new_index is not None:
            index = new_index
            continue
        raise ValueError(f"Wrong character {source_code[index]!r} at index {index}")

    return tokens
