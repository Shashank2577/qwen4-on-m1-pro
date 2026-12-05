def full_match(pattern: str, s: str) -> bool:
    """Return True iff the whole string ``s`` matches ``pattern``.

    Pattern syntax
    --------------
      * lowercase letters      -> literal character
      * '.'                    -> any single character
      * '(' ... ')'            -> grouping
      * '|'                    -> alternation (branches may be empty)
      * '*' '+' '?'            -> postfix repetition (on a letter, '.' or group)

    Implementation
    --------------
    The pattern is parsed into an AST and compiled into an NFA using
    Thompson's construction (O(len(pattern)) states).  The string is then
    matched by simulating, simultaneously, the whole *set* of currently
    reachable NFA states for every input position (epsilon closures are
    computed with an explicit stack, each state is visited once per step).
    There is no backtracking, so the running time is
    O(len(pattern) * len(s)) -- polynomial.
    """

    # ------------------------------------------------------------------
    # 1. Parsing
    # ------------------------------------------------------------------
    n_pat = len(pattern)
    pos = 0

    def parse_alt():
        nonlocal pos
        branches = [parse_concat()]
        while pos < n_pat and pattern[pos] == '|':
            pos += 1
            branches.append(parse_concat())
        return ('alt', branches)

    def parse_concat():
        nonlocal pos
        items = []
        while pos < n_pat and pattern[pos] not in '|)':
            items.append(parse_term())
        return ('cat', items)

    def parse_term():
        nonlocal pos
        node = parse_atom()
        while pos < n_pat and pattern[pos] in '*+?':
            op = pattern[pos]
            pos += 1
            node = ('rep', node, op)
        return node

    def parse_atom():
        nonlocal pos
        c = pattern[pos]
        if c == '(':
            pos += 1
            node = parse_alt()
            if pos < n_pat and pattern[pos] == ')':
                pos += 1
            return node
        pos += 1
        if c == '.':
            return ('dot',)
        return ('lit', c)

    ast = parse_alt()

    # ------------------------------------------------------------------
    # 2. Thompson NFA construction
    #    trans[state] is a list of entries:
    #        ('eps', target)        epsilon transition
    #        ('lit', target, char)  consume exactly char
    #        ('dot', target)        consume any character
    # ------------------------------------------------------------------
    trans = []

    def new_state():
        trans.append([])
        return len(trans) - 1

    def build(node):
        """Return (start_state, end_state) for the sub-pattern."""
        kind = node[0]

        if kind == 'lit':
            st, en = new_state(), new_state()
            trans[st].append(('lit', en, node[1]))
            return st, en

        if kind == 'dot':
            st, en = new_state(), new_state()
            trans[st].append(('dot', en))
            return st, en

        if kind == 'cat':
            children = node[1]
            if not children:
                st, en = new_state(), new_state()
                trans[st].append(('eps', en))
                return st, en
            start = end = None
            for child in children:
                cs, ce = build(child)
                if start is None:
                    start = cs
                else:
                    trans[end].append(('eps', cs))
                end = ce
            return start, end

        if kind == 'alt':
            st, en = new_state(), new_state()
            for branch in node[1]:
                bs, be = build(branch)
                trans[st].append(('eps', bs))
                trans[be].append(('eps', en))
            return st, en

        # kind == 'rep'
        body, op = node[1], node[2]
        st, en = new_state(), new_state()
        bs, be = build(body)
        if op == '?':
            trans[st].append(('eps', bs))
            trans[st].append(('eps', en))
            trans[be].append(('eps', en))
        elif op == '*':
            trans[st].append(('eps', bs))
            trans[st].append(('eps', en))
            trans[be].append(('eps', bs))
            trans[be].append(('eps', en))
        else:  # '+'
            trans[st].append(('eps', bs))
            trans[be].append(('eps', bs))
            trans[be].append(('eps', en))
        return st, en

    start, accept = build(ast)

    # ------------------------------------------------------------------
    # 3. Subset (NFA-set) simulation -- no backtracking
    # ------------------------------------------------------------------
    def advance(cur, ch):
        nxt = set()
        stack = []
        for st in cur:
            for t in trans[st]:
                k = t[0]
                if k == 'dot':
                    tgt = t[1]
                    if tgt not in nxt:
                        nxt.add(tgt)
                        stack.append(tgt)
                elif k == 'lit' and t[2] == ch:
                    tgt = t[1]
                    if tgt not in nxt:
                        nxt.add(tgt)
                        stack.append(tgt)
        while stack:
            st = stack.pop()
            for t in trans[st]:
                if t[0] == 'eps':
                    tgt = t[1]
                    if tgt not in nxt:
                        nxt.add(tgt)
                        stack.append(tgt)
        return nxt

    current = set()
    stack = [start]
    current.add(start)
    while stack:
        st = stack.pop()
        for t in trans[st]:
            if t[0] == 'eps':
                tgt = t[1]
                if tgt not in current:
                    current.add(tgt)
                    stack.append(tgt)

    for ch in s:
        if not current:
            return False
        current = advance(current, ch)

    return accept in current


if __name__ == '__main__':
    tests = [
        ('a', 'a', True),
        ('a', 'b', False),
        ('', '', True),
        ('a*', '', True),
        ('a*', 'aaa', True),
        ('a+', '', False),
        ('a+', 'aa', True),
        ('a?', '', True),
        ('a?', 'aa', False),
        ('.', '', False),
        ('.', 'x', True),
        ('a.c', 'abc', True),
        ('(a|b)+c', 'ababc', True),
        ('(a|b)+c', 'abab', False),
        ('(|a)', '', True),
        ('(|a)', '', True),
        ('(ab|cd)*ef', 'abcdabef', True),
        ('(ab|cd)*ef', 'abdabef', False),
        ('a*b*', 'aabbbb', True),
        ('(a*)*b', 'a' * 2000, False),
        ('(a|ab)*', 'aabab', True),
        ('((a)*)*', 'aaaa', True),
        ('(a?)+', '', True),
    ]
    for pat, txt, expected in tests:
        got = full_match(pat, txt)
        assert got == expected, (pat, txt, expected, got)
    print('all tests passed')
