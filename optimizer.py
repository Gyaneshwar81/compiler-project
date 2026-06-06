# optimizer.py
from ast_nodes import Number, Var, UnaryOp, BinOp, Assign, Program

class Optimizer:
    def optimize(self, node):
        method = 'opt_' + node.__class__.__name__
        fn = getattr(self, method, self.generic_opt)
        return fn(node)

    def generic_opt(self, node):
        return node

    def opt_Program(self, program: Program):
        return Program([self.optimize(s) for s in program.statements])

    def opt_Number(self, num: Number):
        return num

    def opt_Var(self, var: Var):
        return var

    def opt_UnaryOp(self, u: UnaryOp):
        operand = self.optimize(u.operand)
        if isinstance(operand, Number):
            if u.op == '+':
                return Number(+operand.value)
            if u.op == '-':
                return Number(-operand.value)
        return UnaryOp(u.op, operand)

    def opt_BinOp(self, b: BinOp):
        left = self.optimize(b.left)
        right = self.optimize(b.right)

        if isinstance(left, Number) and isinstance(right, Number):
            try:
                if b.op == '+': return Number(left.value + right.value)
                if b.op == '-': return Number(left.value - right.value)
                if b.op == '*': return Number(left.value * right.value)
                if b.op == '/': return Number(left.value / right.value)
                if b.op in ('^', '**'): return Number(left.value ** right.value)
            except Exception:
                pass

        if b.op == '*':
            if isinstance(left, Number) and left.value == 1: return right
            if isinstance(right, Number) and right.value == 1: return left
            if isinstance(left, Number) and left.value == 0: return Number(0)
            if isinstance(right, Number) and right.value == 0: return Number(0)
        if b.op == '+':
            if isinstance(left, Number) and left.value == 0: return right
            if isinstance(right, Number) and right.value == 0: return left
        if b.op == '-':
            if isinstance(right, Number) and right.value == 0: return left

        return BinOp(left, b.op, right)

    def opt_Assign(self, a: Assign):
        return Assign(a.name, self.optimize(a.expr))
