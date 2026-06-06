# lexer.py
import re

TOKEN_SPEC = [
    ('NUMBER',   r"\d+(?:\.\d+)?"),
    ('IDENT',    r"[A-Za-z_]\w*"),
    ('PLUS',     r"\+"),
    ('MINUS',    r"-"),
    ('MUL',      r"\*"),
    ('DIV',      r"/"),
    ('POW',      r"\^"),
    ('LPAREN',   r"\("),
    ('RPAREN',   r"\)"),
    ('ASSIGN',   r"="),
    ('SKIP',     r"[ \t]+"),
    ('NEWLINE',  r"\n+"),
    ('MISMATCH', r".")
]

TOK_REGEX = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPEC)

class Token:
    def __init__(self, type_, value, pos):
        self.type = type_
        self.value = value
        self.pos = pos

    def __repr__(self):
        return f"Token({self.type}, {self.value!r}, {self.pos})"

def tokenize(text):
    for mo in re.finditer(TOK_REGEX, text):
        kind = mo.lastgroup
        val = mo.group()
        if kind == 'NUMBER':
            if '.' in val:
                val = float(val)
            else:
                val = int(val)
            yield Token('NUMBER', val, mo.start())
        elif kind == 'IDENT':
            yield Token('IDENT', val, mo.start())
        elif kind in ('SKIP', 'NEWLINE'):
            continue
        elif kind == 'MISMATCH':
            raise SyntaxError(f'Unexpected character {val!r} at position {mo.start()}')
        else:
            yield Token(kind, val, mo.start())
    yield Token('EOF', None, len(text))
