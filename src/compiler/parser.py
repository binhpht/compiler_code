from compiler.tokenizer import Token
import compiler.ast as ast


def parse(tokens: list[Token]) -> ast.Expression:
    pos = 0
    last_location = 0
    if (tokens):
        last_location = tokens[-1].location
    else:
        last_location = None

    def peek() -> Token:
        if pos < len(tokens):
            return tokens[pos]
        else:
            return Token(
                location=last_location,
                type="end",
                text="",
            )

    def consume(expected: str | list[str] | None = None) -> Token:
        nonlocal pos, last_location
        token = peek()

        if isinstance(expected, str) and token.text != expected:
            raise Exception(f'{token.location}: expected "{expected}"')

        if isinstance(expected, list) and token.text not in expected:
            comma_separated = ", ".join([f'"{e}"' for e in expected])
            raise Exception(f'{token.location}: expected one of: {comma_separated}')

        pos += 1
        last_location = token.location
        return token

    # ---- Parsing functions ----

    def parse_int_literal() -> ast.Literal:
        if peek().type != "int_literal":
            raise Exception(f'{peek().location}: expected an integer literal')
        token = consume()
        return ast.Literal(int(token.text))

    def parse_identifier() -> ast.Identifier:
        if peek().type != "identifier":
            raise Exception(f'{peek().location}: expected an identifier')
        token = consume()
        return ast.Identifier(token.text)

    def parse_parenthesized() -> ast.Expression:
        consume("(")
        expr = parse_expression()
        consume(")")
        return expr

    def parse_if_expression() -> ast.Expression:
        consume("if")

        condition = parse_expression()

        consume("then")

        then_branch = parse_expression()

        else_branch = None
        if peek().text == "else":
            consume("else")
            else_branch = parse_expression()

        # IMPORTANT: match your AST class + field names exactly
        return ast.IfElseExpression(
            condition_expression=condition,
            then_expresison=then_branch,
            else_expression=else_branch,
        )

    def parse_factor() -> ast.Expression:
        if peek().text == "if":
            return parse_if_expression()
        elif peek().text == "(":
            return parse_parenthesized()
        elif peek().text == "true":
            consume()
            return ast.Literal(True)
        elif peek().text == "false":
            consume()
            return ast.Literal(False)
        elif peek().type == "int_literal":
            return parse_int_literal()
        elif peek().type == "identifier":
            return parse_identifier()
        else:
            raise Exception(
                f'{peek().location}: expected "if", "(", an integer literal or an identifier'
            )

    def parse_term() -> ast.Expression:
        left = parse_factor()
        while peek().text in ["*", "/"]:
            operator_token = consume()
            operator = operator_token.text
            right = parse_factor()
            left = ast.BinaryOp(left, operator, right)
        return left

    def parse_expression() -> ast.Expression:
        left = parse_term()
        while peek().text in ["+", "-"]:
            operator_token = consume()
            operator = operator_token.text
            right = parse_term()
            left = ast.BinaryOp(left, operator, right)
        return left

    # ---- Entry point ----
    if peek().type == "end":
        raise Exception("Need an expression")

    build_ast = parse_expression()

    if peek().type != "end":
        t = peek()
        raise Exception(f'{t.location}: unexpected token "{t.text}"')

    return build_ast
