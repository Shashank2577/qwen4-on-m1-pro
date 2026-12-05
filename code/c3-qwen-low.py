def lis_indices(a: list[int]) -> list[int]:
    """
    Return the 0-based indices (increasing) of a longest strictly increasing
    subsequence of `a`; among all longest ones the lexicographically smallest
    index list is returned.  O(n log n) time, O(n) memory.

    Idea
    ----
    f[i] = length of the longest strictly increasing subsequence *starting* at i.
    An index can start a longest (length L) subsequence iff f[i] == L, and the
    lexicographically smallest answer is built greedily: take the smallest i with
    f[i] == L, then repeatedly take the smallest j > p with a[j] > a[p] and
    f[j] == f[p] - 1   (such a j always exists when f[p] > 1, and from it a full
    chain of length f[j] exists, so the greedy never gets stuck).

    Both f[] and the "next" pointer are obtained in one right-to-left sweep with a
    Fenwick tree over the (value-reversed) ranks: for a query we need
    max{ f[j] : j > i, a[j] > a[i] } together with the *smallest* index attaining
    that maximum -- exactly what the node aggregates (max, min-index-of-max) give.
    """
    n = len(a)
    if n <= 1:
        return list(range(n))

    # ---- coordinate compression (0 = smallest value) -------------------------
    uniq = sorted(set(a))
    m = len(uniq)
    rank = {v: i for i, v in enumerate(uniq)}
    ranks = [rank[v] for v in a]

    # ---- Fenwick tree: tmax[p]/tidx[p] = (best f, smallest index with it) ----
    tmax = [0] * (m + 1)
    tidx = [0] * (m + 1)

    f = [0] * n        # longest strictly increasing subsequence starting at i
    nxt = [-1] * n     # smallest admissible successor index (or -1)

    for i, ri in zip(reversed(ranks), range(n - 1, -1, -1)):
        p = m - ri                 # 1-based slot of this value (values reverse order)
        k = p - 1                  # prefix [1..k] == all values strictly greater

        bm = -1                    # best f found
        bi = -1                    # smallest index attaining it
        while k:
            vm = tmax[k]
            if vm > bm:
                bm = vm
                bi = tidx[k]
            elif vm == bm and tidx[k] < bi:
                bi = tidx[k]
            k &= k - 1             # k -= k & -k

        if bm > 0:
            fi = bm + 1
            nx = bi
        else:
            fi = 1
            nx = -1

        f[i] = fi
        nxt[i] = nx

        # insert i (its index is smaller than every already inserted one)
        while p <= m:
            if tmax[p] <= fi:      # larger max -> take it; equal max -> smaller index
                tmax[p] = fi
                tidx[p] = i
            p += p & -p

    start = f.index(max(f))        # smallest index that can start an LIS
    res = [start]
    cur = start
    while f[cur] > 1:
        cur = nxt[cur]
        res.append(cur)
    return res
