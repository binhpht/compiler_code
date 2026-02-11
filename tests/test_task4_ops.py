import compiler.ast as ast
from compiler.parser import parse
from compiler.tokenizer import tokenize


def test_mod_precedence():
    expr = parse(tokenize("1 + 2 % 3"))
    assert expr == ast.BinaryOp(
        ast.Literal(1),
        "+",
        ast.BinaryOp(ast.Literal(2), "%", ast.Literal(3)),
    )


def test_comparisons_and_eq_precedence():
    expr = parse(tokenize("a < b == c"))
    assert expr == ast.BinaryOp(
        ast.BinaryOp(ast.Identifier("a"), "<", ast.Identifier("b")),
        "==",
        ast.Identifier("c"),
    )


def test_and_or_precedence():
    expr = parse(tokenize("a or b and c"))
    assert expr == ast.BinaryOp(
        ast.Identifier("a"),
        "or",
        ast.BinaryOp(ast.Identifier("b"), "and", ast.Identifier("c")),
    )


def test_unary_chaining():
    expr = parse(tokenize("not not -x"))
    assert expr == ast.UnaryOp(
        "not",
        ast.UnaryOp(
            "not",
            ast.UnaryOp("-", ast.Identifier("x")),
        ),
    )


def test_assignment_right_associative():
    expr = parse(tokenize("a = b = c"))
    assert expr == ast.BinaryOp(
        ast.Identifier("a"),
        "=",
        ast.BinaryOp(ast.Identifier("b"), "=", ast.Identifier("c")),
    )


def test_assignment_lowest_precedence():
    expr = parse(tokenize("a = 1 + 2 * 3"))
    assert expr == ast.BinaryOp(
        ast.Identifier("a"),
        "=",
        ast.BinaryOp(
            ast.Literal(1),
            "+",
            ast.BinaryOp(ast.Literal(2), "*", ast.Literal(3)),
        ),
    )
