def full_match(pattern: str, s: str) -> bool:
    eps = []    # eps[i]: states reachable from i without consuming input
    edge = []   # edge[i]: None or (symbol, target)

    def new_state():
        eps.append([])
        edge.append(None)
        return len(eps) - 1

    def concat(seq):
        if not seq:
            q = new_state()
            return q, q
        for left, right in zip(seq, seq[1:]):
            eps[left[1]].append(right[0])
        return seq[0][0], seq[-1][1]

    def alternate(alts):
        if len(alts) == 1:
            return alts[0]
        start, end = new_state(), new_state()
        for a, b in alts:
            eps[start].append(a)
            eps[b].append(end)
        return start, end

    stack = []
    alts, seq = [], []
    for c in pattern:
        if c == '(':
            stack.append((alts, seq))
            alts, seq = [], []
        elif c == '|':
            alts.append(concat(seq))
            seq = []
        elif c == ')':
            alts.append(concat(seq))
            fragment = alternate(alts)
            alts, seq = stack.pop()
            seq.append(fragment)
        elif c in '*+?':
            a, b = seq.pop()
            start, end = new_state(), new_state()
            eps[start].append(a)
            eps[b].append(end)
            if c in '*?':
                eps[start].append(end)
            if c in '*+':
                eps[b].append(a)
            seq.append((start, end))
        else:
            start, end = new_state(), new_state()
            edge[start] = (c, end)
            seq.append((start, end))

    alts.append(concat(seq))
    start, accept = alternate(alts)

    def closure(states):
        seen = set(states)
        todo = list(seen)
        while todo:
            q = todo.pop()
            for t in eps[q]:
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
        return seen

    current = closure([start])
    for ch in s:
        moved = []
        for q in current:
            e = edge[q]
            if e is not None and (e[0] == '.' or e[0] == ch):
                moved.append(e[1])
        if not moved:
            return False
        current = closure(moved)

    return accept in current
