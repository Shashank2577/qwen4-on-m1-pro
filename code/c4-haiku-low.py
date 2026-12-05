def full_match(pattern: str, s: str) -> bool:
    # ---- Parse pattern into an AST ----
    # Nodes: ('char', c), ('dot',), ('empty',), ('cat', [nodes]), ('alt', [nodes]),
    #        ('star', n), ('plus', n), ('opt', n)
    pos = [0]

    def peek():
        return pattern[pos[0]] if pos[0] < len(pattern) else None

    def parse_alt():
        branches = [parse_seq()]
        while peek() == '|':
            pos[0] += 1
            branches.append(parse_seq())
        return branches[0] if len(branches) == 1 else ('alt', branches)

    def parse_seq():
        items = []
        while peek() not in (None, '|', ')'):
            items.append(parse_postfix())
        if not items:
            return ('empty',)
        return items[0] if len(items) == 1 else ('cat', items)

    def parse_postfix():
        node = parse_atom()
        while peek() in ('*', '+', '?'):
            op = peek()
            pos[0] += 1
            kind = {'*': 'star', '+': 'plus', '?': 'opt'}[op]
            node = (kind, node)
        return node

    def parse_atom():
        c = peek()
        pos[0] += 1
        if c == '(':
            node = parse_alt()
            pos[0] += 1  # consume ')'
            return node
        if c == '.':
            return ('dot',)
        return ('char', c)

    ast = parse_alt()

    # ---- Build an epsilon-NFA (Thompson construction) ----
    eps = []    # eps[state] -> list of states
    trans = []  # trans[state] -> list of (char or None for '.', target)

    def new_state():
        eps.append([])
        trans.append([])
        return len(eps) - 1

    def gen(node, src):
        kind = node[0]
        if kind == 'char':
            dst = new_state()
            trans[src].append((node[1], dst))
            return dst
        if kind == 'dot':
            dst = new_state()
            trans[src].append((None, dst))
            return dst
        if kind == 'empty':
            dst = new_state()
            eps[src].append(dst)
            return dst
        if kind == 'cat':
            cur = src
            for child in node[1]:
                cur = gen(child, cur)
            return cur
        if kind == 'alt':
            dst = new_state()
            for child in node[1]:
                st = new_state()
                eps[src].append(st)
                end = gen(child, st)
                eps[end].append(dst)
            return dst
        if kind == 'star':
            dst = new_state()
            st = new_state()
            eps[src].extend([st, dst])
            end = gen(node[1], st)
            eps[end].extend([st, dst])
            return dst
        if kind == 'plus':
            st = new_state()
            eps[src].append(st)
            end = gen(node[1], st)
            dst = new_state()
            eps[end].extend([st, dst])
            return dst
        if kind == 'opt':
            dst = new_state()
            st = new_state()
            eps[src].extend([st, dst])
            end = gen(node[1], st)
            eps[end].append(dst)
            return dst
        raise ValueError("unknown node")

    start = new_state()
    accept = gen(ast, start)

    # ---- Simulate NFA over s (set-based, polynomial time) ----
    def closure(states):
        stack = list(states)
        seen = set(states)
        while stack:
            st = stack.pop()
            for nx in eps[st]:
                if nx not in seen:
                    seen.add(nx)
                    stack.append(nx)
        return seen

    current = closure({start})
    for ch in s:
        nxt = set()
        for st in current:
            for pred, target in trans[st]:
                if pred is None or pred == ch:
                    nxt.add(target)
        if not nxt:
            return False
        current = closure(nxt)

    return accept in current
