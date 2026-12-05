from bisect import bisect_left, bisect_right


def lis_indices(a: list[int]) -> list[int]:
    n = len(a)
    if n == 0:
        return []

    # f[i] = length of the longest strictly increasing subsequence starting at i.
    # Scan right to left; with c = -a, "a[j] > a[i]" becomes "c[j] < c[i]",
    # so this is a standard strict LIS-ending-at over the reversed array.
    tails = []
    f = [0] * n
    for i in range(n - 1, -1, -1):
        c = -a[i]
        k = bisect_left(tails, c)
        if k == len(tails):
            tails.append(c)
        else:
            tails[k] = c
        f[i] = k + 1

    L = len(tails)  # length of the LIS

    # levels[l] = indices i (increasing) with f[i] == l.
    levels = [[] for _ in range(L + 1)]
    for i in range(n):
        levels[f[i]].append(i)

    # Greedy lexicographic construction:
    # - first index: smallest index with f == L
    # - next index: smallest index > prev with f == remaining length.
    # Within one level, values are non-increasing by index (if i < j had
    # a[i] < a[j], then f[i] > f[j]), so the first level entry after prev
    # always has a value > a[prev] whenever a valid continuation exists.
    result = []
    prev = -1
    for rem in range(L, 0, -1):
        lev = levels[rem]
        if prev < 0:
            j = lev[0]
        else:
            j = lev[bisect_right(lev, prev)]
        result.append(j)
        prev = j
    return result
