from dataclasses import dataclass

@dataclass
class Expression:
    """Base class for AST nodes representing expressions."""

@dataclass
class Literal(Expression):
    value: int | bool

@dataclass
class Identifier(Expression):
    name: str

@dataclass
class BinaryOp(Expression):
    """AST node for a binary operation like `A + B`"""
    left: Expression
    op: str
    right: Expression

@dataclass
class IfElseExpression(Expression):
    condition_expression: Expression
    then_expresison: Expression
    else_expression: Expression | None 

@dataclass
class CallExpression(Expression):
    function: Identifier
    arguments: list[Expression]

@dataclass
class UnaryOp(Expression):
    op:str
    operand: Expression