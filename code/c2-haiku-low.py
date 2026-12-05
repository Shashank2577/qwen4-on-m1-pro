def evaluate(expr: str) -> int:
    # ---- Tokenizer ----
    tokens = []
    i = 0
    n = len(expr)
    while i < n:
        c = expr[i]
        if c.isspace():
            i += 1
            continue
        if '0' <= c <= '9':
            j = i
            while j < n and '0' <= expr[j] <= '9':
                j += 1
            tokens.append(int(expr[i:j]))
            i = j
            continue
        if c in '+-*/%^()':
            tokens.append(c)
            i += 1
            continue
        raise ValueError(f"Unexpected character {c!r} at position {i}")

    pos = [0]

    def peek():
        return tokens[pos[0]] if pos[0] < len(tokens) else None

    def take():
        t = peek()
        pos[0] += 1
        return t

    # Grammar:
    #   expr   := term (('+' | '-') term)*
    #   term   := unary (('*' | '/' | '%') unary)*
    #   unary  := '-' unary | power
    #   power  := atom ('^' unary)?        (right-associative)
    #   atom   := NUMBER | '(' expr ')'

    def parse_expr():
        v = parse_term()
        while peek() in ('+', '-'):
            op = take()
            r = parse_term()
            v = v + r if op == '+' else v - r
        return v

    def parse_term():
        v = parse_unary()
        while peek() in ('*', '/', '%'):
            op = take()
            r = parse_unary()
            if op == '*':
                v = v * r
            else:
                if r == 0:
                    raise ZeroDivisionError("division by zero")
                # Integer division truncating toward zero
                q = abs(v) // abs(r)
                if (v < 0) != (r < 0):
                    q = -q
                if op == '/':
                    v = q
                else:
                    v = v - r * q
        return v

    def parse_unary():
        if peek() == '-':
            take()
            return -parse_unary()
        return parse_power()

    def parse_power():
        base = parse_atom()
        if peek() == '^':
            take()
            exp = parse_unary()  # right-associative; exponent may be unary-signed
            return base ** exp
        return base

    def parse_atom():
        t = peek()
        if t == '(':
            take()
            v = parse_expr()
            if peek() != ')':
                raise ValueError("Expected ')'")
            take()
            return v
        if isinstance(t, int):
            take()
            return t
        raise ValueError(f"Unexpected token {t!r}")

    if not tokens:
        raise ValueError("Empty expression")
    result = parse_expr()
    if pos[0] != len(tokens):
        raise ValueError("Unexpected trailing input")
    return int(result)
