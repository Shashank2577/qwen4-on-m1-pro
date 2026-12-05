from bisect import bisect_left


def lis_indices(a: list[int]) -> list[int]:
    n = len(a)
    f = [0] * n
    tails = []  # tails[k] = smallest negated start value of a subsequence of length k+1

    for i in range(n - 1, -1, -1):
        x = -a[i]
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
        f[i] = k + 1

    need = len(tails)
    result = []
    last = None
    for i in range(n):
        if need == 0:
            break
        if f[i] == need and (last is None or a[i] > last):
            result.append(i)
            last = a[i]
            need -= 1

    return result
