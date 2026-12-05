class _Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos]

    def advance(self):
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def expect_op(self, op):
        kind, value = self.advance()
        if kind != 'op' or value != op:
            raise ValueError(f"expected {op!r}")

    # expr := term (('+' | '-') term)*
    def parse_expr(self):
        value = self.parse_term()
        while self.peek()[0] == 'op' and self.peek()[1] in ('+', '-'):
            op = self.advance()[1]
            rhs = self.parse_term()
            value = value + rhs if op == '+' else value - rhs
        return value

    # term := unary (('*' | '/' | '%') unary)*
    def parse_term(self):
        value = self.parse_unary()
        while self.peek()[0] == 'op' and self.peek()[1] in ('*', '/', '%'):
            op = self.advance()[1]
            rhs = self.parse_unary()
            if op == '*':
                value = value * rhs
            elif op == '/':
                value = _trunc_div(value, rhs)
            else:
                value = value - rhs * _trunc_div(value, rhs)
        return value

    # unary := '-' unary | power
    # Unary minus binds looser than '^', so -2^2 == -(2^2).
    def parse_unary(self):
        if self.peek() == ('op', '-'):
            self.advance()
            return -self.parse_unary()
        return self.parse_power()

    # power := primary ('^' unary)?   (right-associative via recursion)
    def parse_power(self):
        base = self.parse_primary()
        if self.peek() == ('op', '^'):
            self.advance()
            exponent = self.parse_unary()
            if exponent < 0:
                raise ValueError("negative exponents are not supported")
            return base ** exponent
        return base

    # primary := NUMBER | '(' expr ')'
    def parse_primary(self):
        kind, value = self.advance()
        if kind == 'num':
            return value
        if (kind, value) == ('op', '('):
            inner = self.parse_expr()
            self.expect_op(')')
            return inner
        raise ValueError("unexpected token")


def _trunc_div(a, b):
    """Integer division truncating toward zero."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def _tokenize(expr):
    tokens = []
    i = 0
    n = len(expr)
    while i < n:
        c = expr[i]
        if c.isspace():
            i += 1
        elif '0' <= c <= '9':
            j = i
            while j < n and '0' <= expr[j] <= '9':
                j += 1
            tokens.append(('num', int(expr[i:j])))
            i = j
        elif c in '+-*/%^()':
            tokens.append(('op', c))
            i += 1
        else:
            raise ValueError(f"unexpected character {c!r}")
    tokens.append(('end', None))
    return tokens


def evaluate(expr: str) -> int:
    tokens = _tokenize(expr)
    parser = _Parser(tokens)
    result = parser.parse_expr()
    if parser.peek() != ('end', None):
        raise ValueError("unexpected trailing input")
    return result
