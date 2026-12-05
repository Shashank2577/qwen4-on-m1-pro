from bisect import bisect_left


def lis_indices(a: list[int]) -> list[int]:
    n = len(a)
    start = [0] * n
    tails = []

    # start[i] = length of the longest strictly increasing subsequence beginning at i
    for i in range(n - 1, -1, -1):
        x = -a[i]
        pos = bisect_left(tails, x)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
        start[i] = pos + 1

    need = len(tails)
    result = []
    last = None

    # Greedily take the earliest index that can still complete a longest subsequence
    for i in range(n):
        if need == 0:
            break
        if start[i] == need and (last is None or a[i] > last):
            result.append(i)
            last = a[i]
            need -= 1

    return result
