import pytest

import compiler.ast as ast
from compiler.parser import parse
from compiler.tokenizer import tokenize

def test_if_then_else_basic():
    expr = parse(tokenize("if a then a + c else x * y"))
    assert expr == ast.IfElseExpression(
        condition_expression=ast.Identifier("a"),
        then_expresison=ast.BinaryOp(
            ast.Identifier("a"),
            "+",
            ast.Identifier("c"),
        ),
        else_expression=ast.BinaryOp(
            ast.Identifier("x"),
            "*",
            ast.Identifier("y"),
        ),
    )


def test_if_then_without_else():
    expr = parse(tokenize("if a then a + c"))
    assert expr == ast.IfElseExpression(
        condition_expression=ast.Identifier("a"),
        then_expresison=ast.BinaryOp(
            ast.Identifier("a"),
            "+",
            ast.Identifier("c"),
        ),
        else_expression=None,
    )


def test_nested_if_expression():
    expr = parse(tokenize("if a then if b then 1 else 2 else 3"))
    assert expr == ast.IfElseExpression(
        condition_expression=ast.Identifier("a"),
        then_expresison=ast.IfElseExpression(
            condition_expression=ast.Identifier("b"),
            then_expresison=ast.Literal(1),
            else_expression=ast.Literal(2),
        ),
        else_expression=ast.Literal(3),
    )


def test_parenthesized_if_in_expression():
    expr = parse(tokenize("(if true then 2 else 3) * 4"))
    assert expr == ast.BinaryOp(
        ast.IfElseExpression(
            condition_expression=ast.Literal(True),
            then_expresison=ast.Literal(2),
            else_expression=ast.Literal(3),
        ),
        "*",
        ast.Literal(4),
    )


# -------------------
# Failure cases
# -------------------

def test_missing_then_fails():
    with pytest.raises(Exception):
        parse(tokenize("if a b else c"))


def test_missing_condition_fails():
    with pytest.raises(Exception):
        parse(tokenize("if then 1 else 2"))


def test_missing_then_branch_fails():
    with pytest.raises(Exception):
        parse(tokenize("if a then else 2"))


def test_else_without_expr_fails():
    with pytest.raises(Exception):
        parse(tokenize("if a then 1 else"))
