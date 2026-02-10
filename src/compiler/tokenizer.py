from __future__ import annotations
from dataclasses import dataclass
import re

space = re.compile(r"\s+")
comments = re.compile(r"//[^\n]*|#[^\n]*")
indentity = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
number = re.compile(r"[0-9]+")
op = re.compile(r"==|!=|<=|>=|[+\-*/%=<>]")   
punct = re.compile(r"[(){};,]")              


@dataclass
class Location:
    index: int

    def __str__(self) -> str:
        return f"@{self.index}"


@dataclass
class Token:
    location: Location
    type: str
    text: str


def process(pattern,
            source_code,
            index,
            tokens,
            token_type,
            append):
    m = pattern.match(source_code, index)
    if not m:
        return None

    if append:
        tokens.append(
            Token(
                location=Location(index),
                type=token_type,
                text=m.group(0),
            )
        )
    return m.end()


def tokenize(source_code: str) -> list[Token]:
    tokens: list[Token] = []
    index = 0

    while index < len(source_code):
        new_index = process(space, source_code, index, tokens, token_type=None, append=False)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(comments, source_code, index, tokens, token_type=None, append=False)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(op, source_code, index, tokens, token_type="op", append=True)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(punct, source_code, index, tokens, token_type="punct", append=True)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(indentity, source_code, index, tokens, token_type="identifier", append=True)
        if new_index is not None:
            index = new_index
            continue

        new_index = process(number, source_code, index, tokens, token_type="int_literal", append=True)
        if new_index is not None:
            index = new_index
            continue

        raise ValueError(f"Wrong character {source_code[index]!r} at index {index}")

    return tokens
