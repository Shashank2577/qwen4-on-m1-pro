def min_window(s: str, t: str) -> str:
    """
    Return the shortest substring of `s` that contains every character of `t`
    with at least the multiplicity in `t`. If several such substrings share the
    minimal length, the leftmost one is returned. Returns '' if `t` is empty
    or no such substring exists.

    Time: O(len(s) + len(t)); Space: O(distinct chars).
    """
    if not s or not t:
        return ''

    # Required counts.
    need = {}
    for c in t:
        need[c] = need.get(c, 0) + 1

    # Quick fail: any required char absent from s makes it impossible.
    s_chars = set(s)
    for c in need:
        if c not in s_chars:
            return ''

    window = {}
    missing = len(need)      # number of required chars not yet fully covered
    best = ''
    best_len = len(s) + 1    # any real answer is shorter than this
    left = 0
    get = window.get

    for right, c in enumerate(s):
        window[c] = get(c, 0) + 1
        req = need.get(c)
        if req is not None and window[c] == req:
            missing -= 1

        if missing == 0:
            # Shrink from the left while the window stays valid.
            while True:
                cur_len = right - left + 1
                if cur_len < best_len:
                    best_len = cur_len
                    best = s[left:right + 1]
                    if best_len == len(t):      # cannot do better
                        return best
                lc = s[left]
                wc = window[lc] - 1
                window[lc] = wc
                r = need.get(lc)
                if r is not None and wc < r:
                    missing += 1
                left += 1
                if missing:
                    break

    return best
