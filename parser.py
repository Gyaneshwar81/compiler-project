# parser.py
from lexer import tokenize, Token
from ast_nodes import Number, Var, UnaryOp, BinOp, Assign, Program

class Parser:
    def __init__(self, text):
        self.tokens = list(tokenize(text))
        self.pos = 0
        self.current = self.tokens[self.pos]

    def _advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current = self.tokens[self.pos]
        else:
            self.current = Token('EOF', None, self.pos)

    def _accept(self, type_):
        if self.current.type == type_:
            val = self.current.value
            self._advance()
            return val
        return None

    def _expect(self, type_):
        val = self._accept(type_)
        if val is None:
            raise SyntaxError(f'Expected {type_} at pos {self.current.pos}')
        return val

    def parse(self):
        stmts = []
        while self.current.type != 'EOF':
            stmts.append(self.statement())
        return Program(stmts)

    def statement(self):
        # allow: IDENT = expr  or expr
        if self.current.type == 'IDENT':
            next_tok = self.tokens[self.pos + 1] if self.pos + 1 < len(self.tokens) else None
            if next_tok and next_tok.type == 'ASSIGN':
                name = self.current.value
                self._advance()
                self._advance()
                expr = self.expr()
                return Assign(name, expr)
        return self.expr()

    def expr(self):
        node = self.term()
        while self.current.type in ('PLUS', 'MINUS'):
            op = self.current.value
            self._advance()
            right = self.term()
            node = BinOp(node, op, right)
        return node

    def term(self):
        node = self.power()
        while self.current.type in ('MUL', 'DIV'):
            op = self.current.value
            self._advance()
            right = self.power()
            node = BinOp(node, op, right)
        return node

    def power(self):
        node = self.factor()
        if self.current.type == 'POW':
            self._advance()
            right = self.power()
            node = BinOp(node, '^', right)
        return node

    def factor(self):
        if self.current.type == 'PLUS':
            self._advance()
            return UnaryOp('+', self.factor())
        if self.current.type == 'MINUS':
            self._advance()
            return UnaryOp('-', self.factor())
        if self.current.type == 'NUMBER':
            val = self.current.value
            self._advance()
            return Number(val)
        if self.current.type == 'IDENT':
            name = self.current.value
            self._advance()
            return Var(name)
        if self.current.type == 'LPAREN':
            self._advance()
            node = self.expr()
            self._expect('RPAREN')
            return node
        raise SyntaxError(f'Unexpected token {self.current} in factor')

def parse_text(text):
    p = Parser(text)
    return p.parse()
