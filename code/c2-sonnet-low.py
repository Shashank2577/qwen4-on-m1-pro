def evaluate(expr: str) -> int:
    # "n" is unary minus
    prec = {"+": 1, "-": 1, "*": 2, "/": 2, "%": 2, "n": 3, "^": 4}
    values = []
    ops = []

    def trunc_div(a, b):
        q = abs(a) // abs(b)
        return q if (a < 0) == (b < 0) else -q

    def apply():
        op = ops.pop()
        if op == "n":
            values.append(-values.pop())
            return
        b = values.pop()
        a = values.pop()
        if op == "+":
            values.append(a + b)
        elif op == "-":
            values.append(a - b)
        elif op == "*":
            values.append(a * b)
        elif op == "/":
            values.append(trunc_div(a, b))
        elif op == "%":
            values.append(a - b * trunc_div(a, b))
        else:
            values.append(a ** b)

    i = 0
    n = len(expr)
    expect_operand = True
    while i < n:
        c = expr[i]
        if c.isspace():
            i += 1
            continue
        if c in "0123456789":
            j = i
            while j < n and expr[j] in "0123456789":
                j += 1
            if not expect_operand:
                raise ValueError("unexpected number")
            values.append(int(expr[i:j]))
            expect_operand = False
            i = j
            continue
        if c == "(":
            if not expect_operand:
                raise ValueError("unexpected '('")
            ops.append(c)
        elif c == ")":
            if expect_operand:
                raise ValueError("unexpected ')'")
            while ops and ops[-1] != "(":
                apply()
            if not ops:
                raise ValueError("unbalanced parentheses")
            ops.pop()
        elif expect_operand:
            if c != "-":
                raise ValueError("unexpected operator")
            ops.append("n")
        else:
            if c not in "+-*/%^":
                raise ValueError("invalid character")
            while ops and ops[-1] != "(" and (
                prec[ops[-1]] > prec[c]
                or (prec[ops[-1]] == prec[c] and c != "^")
            ):
                apply()
            ops.append(c)
            expect_operand = True
        i += 1

    if expect_operand:
        raise ValueError("incomplete expression")
    while ops:
        if ops[-1] == "(":
            raise ValueError("unbalanced parentheses")
        apply()
    return values[0]
