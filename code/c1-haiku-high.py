def min_window(s: str, t: str) -> str:
    if not t or len(t) > len(s):
        return ''

    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1

    required = len(need)   # distinct characters that must be satisfied
    have = {}
    formed = 0             # distinct characters currently satisfied
    best_len = len(s) + 1
    best_l = 0
    l = 0

    for r, ch in enumerate(s):
        if ch in need:
            have[ch] = have.get(ch, 0) + 1
            if have[ch] == need[ch]:
                formed += 1

        while formed == required:
            # Strict '<' keeps the leftmost window among equal-length ones.
            if r - l + 1 < best_len:
                best_len = r - l + 1
                best_l = l

            lc = s[l]
            if lc in need:
                if have[lc] == need[lc]:
                    formed -= 1
                have[lc] -= 1
            l += 1

    return s[best_l:best_l + best_len] if best_len <= len(s) else ''
