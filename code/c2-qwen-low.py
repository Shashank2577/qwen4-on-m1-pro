def evaluate(expr: str) -> int:
    """
    Evaluate an arithmetic expression over non-negative integers.

    Supported syntax
    ----------------
    * binary operators: +  -  *  /  %  ^      (^ = exponentiation)
    * unary minus
    * parentheses and arbitrary spaces

    Precedence / associativity
    --------------------------
        lowest   + -                       (left associative)
                 * / %                     (left associative)
                 unary minus               (binds tighter than * / %)
                 ^                         (right associative, and binds
                                            tighter than a unary minus on
                                            its left, so -2^2 == -4)
        highest  atoms / ( ... )

    Semantics
    ---------
        /   integer division truncating toward zero
        %   a % b == a - b * (a / b)   (same truncating division)
    """

    tokens = _tokenize(expr)
    pos = 0

    def peek():
        return tokens[pos] if pos < len(tokens) else None

    def advance():
        nonlocal pos
        tok = tokens[pos]
        pos += 1
        return tok

    # expr := term (('+' | '-') term)*
    def parse_expr():
        value = parse_term()
        while True:
            tok = peek()
            if tok == '+':
                advance()
                value += parse_term()
            elif tok == '-':
                advance()
                value -= parse_term()
            else:
                return value

    # term := unary (('*' | '/' | '%') unary)*
    def parse_term():
        value = parse_unary()
        while True:
            tok = peek()
            if tok == '*':
                advance()
                value *= parse_unary()
            elif tok == '/' or tok == '%':
                advance()
                rhs = parse_unary()
                quotient = _trunc_div(value, rhs)
                value = quotient if tok == '/' else value - rhs * quotient
            else:
                return value

    # unary := '-' unary | power
    def parse_unary():
        if peek() == '-':
            advance()
            return -parse_unary()
        return parse_power()

    # power := atom ('^' unary)?        (right associative)
    def parse_power():
        base = parse_atom()
        if peek() == '^':
            advance()
            exponent = parse_unary()
            return _ipow(base, exponent)
        return base

    # atom := NUMBER | '(' expr ')'
    def parse_atom():
        tok = peek()
        if tok is None:
            raise ValueError("unexpected end of expression")
        if isinstance(tok, int):
            advance()
            return tok
        if tok == '(':
            advance()
            value = parse_expr()
            if peek() != ')':
                raise ValueError("missing closing parenthesis")
            advance()
            return value
        raise ValueError("unexpected token: %r" % (tok,))

    result = parse_expr()
    if pos != len(tokens):
        raise ValueError("unexpected trailing input at token %d" % pos)
    return result


def _tokenize(text: str):
    """Split the expression into integers and single-character operators."""
    toks = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch.isspace():
            i += 1
        elif ch.isdigit():
            j = i
            while j < n and text[j].isdigit():
                j += 1
            toks.append(int(text[i:j]))
            i = j
        elif ch in '+-*/%^()':
            toks.append(ch)
            i += 1
        else:
            raise ValueError("invalid character in expression: %r" % ch)
    return toks


def _trunc_div(a: int, b: int) -> int:
    """Integer division truncating toward zero."""
    if b == 0:
        raise ZeroDivisionError("division by zero")
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def _ipow(base: int, exp: int) -> int:
    """Integer exponentiation (exponents are non-negative in valid inputs)."""
    if exp == 0:
        return 1
    result = 1
    fact = base
    e = exp
    while e > 0:
        if e & 1:
            result *= fact
        fact *= fact
        e >>= 1
    return result
