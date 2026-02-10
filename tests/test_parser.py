import pytest

import compiler.ast as ast
from compiler.parser import parse
from compiler.tokenizer import tokenize  # rename if your tokenizer function is different


def test_literal():
    expr = parse(tokenize("123"))
    assert expr == ast.Literal(123)


def test_identifier():
    expr = parse(tokenize("x"))
    assert expr == ast.Identifier("x")


def test_precedence_mul_over_add():
    # a + (b * c)
    expr = parse(tokenize("a + b * c"))
    assert expr == ast.BinaryOp(
        ast.Identifier("a"),
        "+",
        ast.BinaryOp(ast.Identifier("b"), "*", ast.Identifier("c")),
    )


def test_parentheses_override_precedence():
    # (a + b) * c
    expr = parse(tokenize("(a + b) * c"))
    assert expr == ast.BinaryOp(
        ast.BinaryOp(ast.Identifier("a"), "+", ast.Identifier("b")),
        "*",
        ast.Identifier("c"),
    )


def test_left_associative_plus():
    # (a + b) + c
    expr = parse(tokenize("a + b + c"))
    assert expr == ast.BinaryOp(
        ast.BinaryOp(ast.Identifier("a"), "+", ast.Identifier("b")),
        "+",
        ast.Identifier("c"),
    )


# -------------------
# Failure cases (Task 1 requirement)
# -------------------

def test_empty_input_fails():
    with pytest.raises(Exception):
        parse(tokenize(""))


def test_garbage_at_end_fails():
    # Must fail: extra token "c" after parsing "a + b"
    with pytest.raises(Exception):
        parse(tokenize("a + b c"))


def test_missing_closing_paren_fails():
    with pytest.raises(Exception):
        parse(tokenize("(1 + 2"))


def test_operator_missing_rhs_fails():
    with pytest.raises(Exception):
        parse(tokenize("a +"))
