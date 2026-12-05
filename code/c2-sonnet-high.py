def evaluate(expr: str) -> int:
    # "neg" is unary minus. It ranks below ^ and above * / %.
    precedence = {"+": 1, "-": 1, "*": 2, "/": 2, "%": 2, "neg": 3, "^": 4}
    digits = "0123456789"
    values = []
    ops = []

    def trunc_div(a, b):
        q = abs(a) // abs(b)
        return q if (a < 0) == (b < 0) else -q

    def apply_top():
        op = ops.pop()
        if op == "neg":
            values.append(-values.pop())
            return
        b = values.pop()
        a = values.pop()
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = trunc_div(a, b)
        elif op == "%":
            result = a - b * trunc_div(a, b)
        else:
            result = a ** b
        values.append(result)

    i = 0
    n = len(expr)
    expect_operand = True

    while i < n:
        c = expr[i]
        if c == " ":
            i += 1
            continue

        if expect_operand:
            if c in digits:
                j = i
                while j < n and expr[j] in digits:
                    j += 1
                values.append(int(expr[i:j]))
                i = j
                expect_operand = False
                continue
            if c == "(":
                ops.append("(")
            elif c == "-":
                # Prefix operators never cause earlier operators to be applied.
                ops.append("neg")
            else:
                raise ValueError(f"Unexpected character {c!r} at position {i}")
        else:
            if c == ")":
                while ops and ops[-1] != "(":
                    apply_top()
                if not ops:
                    raise ValueError("Unmatched ')'")
                ops.pop()
            elif c in "+-*/%^":
                while ops and ops[-1] != "(" and (
                    precedence[ops[-1]] > precedence[c]
                    or (precedence[ops[-1]] == precedence[c] and c != "^")
                ):
                    apply_top()
                ops.append(c)
                expect_operand = True
            else:
                raise ValueError(f"Unexpected character {c!r} at position {i}")
        i += 1

    if expect_operand:
        raise ValueError("Incomplete expression")

    while ops:
        if ops[-1] == "(":
            raise ValueError("Unmatched '('")
        apply_top()

    return values[0]
