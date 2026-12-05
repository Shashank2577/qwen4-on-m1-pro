def full_match(pattern: str, s: str) -> bool:
    eps = []    # eps[i]: states reachable from state i without consuming input
    edge = []   # edge[i]: None, or (char, target) consuming one character

    def new_state():
        eps.append([])
        edge.append(None)
        return len(eps) - 1

    def concat(seq):
        if not seq:
            q = new_state()
            return (q, q)
        for left, right in zip(seq, seq[1:]):
            eps[left[1]].append(right[0])
        return (seq[0][0], seq[-1][1])

    def alternate(alts):
        if len(alts) == 1:
            return alts[0]
        start, end = new_state(), new_state()
        for a, b in alts:
            eps[start].append(a)
            eps[b].append(end)
        return (start, end)

    # Each frame is (finished alternatives, current sequence of fragments).
    stack = [([], [])]
    for c in pattern:
        alts, seq = stack[-1]
        if c == '(':
            stack.append(([], []))
        elif c == ')':
            alts.append(concat(seq))
            stack.pop()
            stack[-1][1].append(alternate(alts))
        elif c == '|':
            alts.append(concat(seq))
            stack[-1] = (alts, [])
        elif c in '*+?':
            a, b = seq.pop()
            start, end = new_state(), new_state()
            eps[start].append(a)
            eps[b].append(end)
            if c != '+':
                eps[start].append(end)   # may skip
            if c != '?':
                eps[b].append(a)         # may repeat
            seq.append((start, end))
        else:
            start, end = new_state(), new_state()
            edge[start] = (c, end)
            seq.append((start, end))

    alts, seq = stack[0]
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
