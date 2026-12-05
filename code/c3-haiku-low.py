import bisect


def lis_indices(a: list[int]) -> list[int]:
    n = len(a)
    if n == 0:
        return []

    # R[i] = length of the longest strictly increasing subsequence starting at i.
    # Scan right-to-left on negated values: a strictly increasing chain in -a
    # read from the right corresponds to a strictly increasing chain in a.
    tails = []
    R = [0] * n
    for i in range(n - 1, -1, -1):
        x = -a[i]
        p = bisect.bisect_left(tails, x)
        if p == len(tails):
            tails.append(x)
        else:
            tails[p] = x
        R[i] = p + 1

    K = len(tails)  # length of the LIS

    # groups[t] = indices i (increasing) with R[i] == t.
    groups = [[] for _ in range(K + 1)]
    for i in range(n):
        groups[R[i]].append(i)

    # Greedy: at each step pick the smallest index in group t that lies after
    # the previous pick. Within one group, values are non-increasing by index,
    # so the first such index always has a value greater than the previous
    # value whenever a valid continuation exists.
    res = []
    prev = -1
    for t in range(K, 0, -1):
        g = groups[t]
        k = bisect.bisect_right(g, prev)
        j = g[k]
        res.append(j)
        prev = j

    return res
