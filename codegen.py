# codegen.py — Evaluator / Code Generator (compatible with your dataclass AST)

from ast_nodes import Number, Var, BinOp, Assign, UnaryOp, Program

class Codegen:
    def __init__(self):
        self.env = {}

    def eval(self, node):
        if isinstance(node, Number):
            return node.value

        elif isinstance(node, Var):
            if node.name in self.env:
                return self.env[node.name]
            else:
                raise NameError(f"Undefined variable '{node.name}'")

        elif isinstance(node, UnaryOp):
            val = self.eval(node.operand)
            if node.op == '+':
                return val
            elif node.op == '-':
                return -val
            else:
                raise ValueError(f"Unknown unary operator '{node.op}'")

        elif isinstance(node, BinOp):
            left = self.eval(node.left)
            right = self.eval(node.right)

            if node.op == '+':
                return left + right
            elif node.op == '-':
                return left - right
            elif node.op == '*':
                return left * right
            elif node.op == '/':
                if right == 0:
                    raise ZeroDivisionError("Division by zero in expression")
                return left / right
            elif node.op == '^':
                return left ** right
            else:
                raise ValueError(f"Unknown operator '{node.op}'")

        elif isinstance(node, Assign):
            value = self.eval(node.expr)
            self.env[node.name] = value
            return value

        elif isinstance(node, Program):
            result = None
            for stmt in node.statements:
                result = self.eval(stmt)
            return result

        else:
            raise TypeError(f"Unsupported AST node type: {type(node).__name__}")
