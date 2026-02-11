from compiler.tokenizer import Token
import compiler.ast as ast


def parse(tokens: list[Token]) -> ast.Expression:
    pos = 0
    last_location = tokens[-1].location if tokens else None

    def peek() -> Token:
        if pos < len(tokens):
            return tokens[pos]
        return Token(location=last_location, type="end", text="")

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

    # ----------------
    # Atoms / basics
    # ----------------

    def parse_int_literal() -> ast.Literal:
        if peek().type != "int_literal":
            raise Exception(f'{peek().location}: expected an integer literal')
        return ast.Literal(int(consume().text))

    def parse_identifier() -> ast.Identifier:
        if peek().type != "identifier":
            raise Exception(f'{peek().location}: expected an identifier')
        return ast.Identifier(consume().text)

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

        return ast.IfElseExpression(
            condition_expression=condition,
            then_expresison=then_branch,
            else_expression=else_branch,
        )

    def parse_call_after_identifier(function_name: ast.Identifier) -> ast.Expression:
        consume("(")

        args: list[ast.Expression] = []
        if peek().text != ")":
            args.append(parse_expression())
            while peek().text == ",":
                consume(",")
                args.append(parse_expression())

        consume(")")

        return ast.CallExpression(
            function=function_name,
            arguments=args,
        )

    # ----------------
    # Primary / unary
    # ----------------

    def parse_primary() -> ast.Expression:
        if peek().text == "if":
            return parse_if_expression()
        if peek().text == "(":
            return parse_parenthesized()
        if peek().text == "true":
            consume()
            return ast.Literal(True)
        if peek().text == "false":
            consume()
            return ast.Literal(False)
        if peek().type == "int_literal":
            return parse_int_literal()
        if peek().type == "identifier":
            name = parse_identifier()
            if peek().text == "(":
                return parse_call_after_identifier(name)
            return name
        raise Exception(f'{peek().location}: expected an expression')

    def parse_unary() -> ast.Expression:
        if peek().text in ["not", "-"]:
            op_tok = consume()
            operand = parse_unary()
            return ast.UnaryOp(op_tok.text, operand)
        return parse_primary()

    # ----------------
    # Binary helpers
    # ----------------

    def parse_left_assoc(next_level, operators: list[str]) -> ast.Expression:
        left = next_level()
        while peek().text in operators:
            op_tok = consume()
            right = next_level()
            left = ast.BinaryOp(left, op_tok.text, right)
        return left

    def parse_right_assoc(next_level, operators: list[str]) -> ast.Expression:
        left = next_level()
        if peek().text in operators:
            op_tok = consume()
            right = parse_right_assoc(next_level, operators)
            return ast.BinaryOp(left, op_tok.text, right)
        return left

    # ----------------
    # Precedence levels
    # ----------------

    def parse_mul() -> ast.Expression:
        return parse_left_assoc(parse_unary, ["*", "/", "%"])

    def parse_add() -> ast.Expression:
        return parse_left_assoc(parse_mul, ["+", "-"])

    def parse_compare() -> ast.Expression:
        return parse_left_assoc(parse_add, ["<", "<=", ">", ">="])

    def parse_eq() -> ast.Expression:
        return parse_left_assoc(parse_compare, ["==", "!="])

    def parse_and() -> ast.Expression:
        return parse_left_assoc(parse_eq, ["and"])

    def parse_or() -> ast.Expression:
        return parse_left_assoc(parse_and, ["or"])

    def parse_assign() -> ast.Expression:
        return parse_right_assoc(parse_or, ["="])

    def parse_expression() -> ast.Expression:
        return parse_assign()

    # ---- Entry point ----
    if peek().type == "end":
        raise Exception("Need an expression")

    build_ast = parse_expression()

    if peek().type != "end":
        t = peek()
        raise Exception(f'{t.location}: unexpected token "{t.text}"')

    return build_ast
