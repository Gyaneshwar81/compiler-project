# ast_nodes.py
from dataclasses import dataclass

@dataclass
class Number:
    value: object

@dataclass
class Var:
    name: str

@dataclass
class UnaryOp:
    op: str
    operand: object

@dataclass
class BinOp:
    left: object
    op: str
    right: object

@dataclass
class Assign:
    name: str
    expr: object

@dataclass
class Program:
    statements: list
