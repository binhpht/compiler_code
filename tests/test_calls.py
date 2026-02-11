import pytest

import compiler.ast as ast
from compiler.parser import parse
from compiler.tokenizer import tokenize


def test_call_one_arg():
    expr = parse(tokenize("f(x)"))
    assert expr == ast.CallExpression(
        function=ast.Identifier("f"),
        arguments=[ast.Identifier("x")],
    )


def test_call_multiple_args_with_expr():
    expr = parse(tokenize("f(x, y + z)"))
    assert expr == ast.CallExpression(
        function=ast.Identifier("f"),
        arguments=[
            ast.Identifier("x"),
            ast.BinaryOp(ast.Identifier("y"), "+", ast.Identifier("z")),
        ],
    )


def test_call_no_args():
    expr = parse(tokenize("f()"))
    assert expr == ast.CallExpression(
        function=ast.Identifier("f"),
        arguments=[],
    )


def test_nested_calls_in_args():
    expr = parse(tokenize("f(g(a), h())"))
    assert expr == ast.CallExpression(
        function=ast.Identifier("f"),
        arguments=[
            ast.CallExpression(
                function=ast.Identifier("g"),
                arguments=[ast.Identifier("a")],
            ),
            ast.CallExpression(
                function=ast.Identifier("h"),
                arguments=[],
            ),
        ],
    )


def test_call_missing_closing_paren_fails():
    with pytest.raises(Exception):
        parse(tokenize("f(x, y"))
