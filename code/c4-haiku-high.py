def full_match(pattern: str, s: str) -> bool:
    # ---------- Parse the pattern into an AST ----------
    n = len(pattern)
    pos = 0

    def parse_alt():
        nonlocal pos
        branches = [parse_concat()]
        while pos < n and pattern[pos] == '|':
            pos += 1
            branches.append(parse_concat())
        if len(branches) == 1:
            return branches[0]
        return ('alt', branches)

    def parse_concat():
        nonlocal pos
        items = []
        while pos < n and pattern[pos] not in '|)':
            items.append(parse_repeat())
        return ('cat', items)

    def parse_repeat():
        nonlocal pos
        node = parse_atom()
        while pos < n and pattern[pos] in '*+?':
            op = pattern[pos]
            pos += 1
            node = (op, node)
        return node

    def parse_atom():
        nonlocal pos
        ch = pattern[pos]
        pos += 1
        if ch == '(':
            node = parse_alt()
            if pos < n and pattern[pos] == ')':
                pos += 1
            return node
        if ch == '.':
            return ('any',)
        return ('chr', ch)

    ast = parse_alt()

    # ---------- Build a Thompson-style NFA (built backwards) ----------
    CHAR, ANY, SPLIT, MATCH = 0, 1, 2, 3
    states = []  # each entry: [kind, char_or_None, outs_list]

    def new_state(kind, ch, outs):
        states.append([kind, ch, outs])
        return len(states) - 1

    def compile_node(node, nxt):
        kind = node[0]
        if kind == 'chr':
            return new_state(CHAR, node[1], [nxt])
        if kind == 'any':
            return new_state(ANY, None, [nxt])
        if kind == 'cat':
            cur = nxt
            for item in reversed(node[1]):
                cur = compile_node(item, cur)
            return cur
        if kind == 'alt':
            starts = [compile_node(b, nxt) for b in node[1]]
            return new_state(SPLIT, None, starts)
        if kind == '*':
            loop = new_state(SPLIT, None, [])
            body = compile_node(node[1], loop)
            states[loop][2].extend([body, nxt])
            return loop
        if kind == '+':
            loop = new_state(SPLIT, None, [])
            body = compile_node(node[1], loop)
            states[loop][2].extend([body, nxt])
            return body
        if kind == '?':
            body = compile_node(node[1], nxt)
            return new_state(SPLIT, None, [body, nxt])
        raise ValueError("unknown node: %r" % (node,))

    match_state = new_state(MATCH, None, [])
    start = compile_node(ast, match_state)

    # ---------- Simulate the NFA on s (set-of-states, no backtracking) ----------
    def closure(seeds):
        seen = set()
        stack = list(seeds)
        result = set()
        while stack:
            st = stack.pop()
            if st in seen:
                continue
            seen.add(st)
            if states[st][0] == SPLIT:
                stack.extend(states[st][2])
            else:
                result.add(st)
        return result

    cur = closure([start])
    for ch in s:
        seeds = []
        for st in cur:
            kind, lit, outs = states[st]
            if kind == ANY or (kind == CHAR and lit == ch):
                seeds.append(outs[0])
        cur = closure(seeds)
        if not cur:
            return False

    return any(states[st][0] == MATCH for st in cur)
