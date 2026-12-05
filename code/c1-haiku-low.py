from collections import Counter


def min_window(s: str, t: str) -> str:
    if not s or not t or len(t) > len(s):
        return ''

    # need[c] = (required count of c in t) - (count of c in current window)
    need = Counter(t)
    missing = len(t)  # total units still required across all characters

    best_len = len(s) + 1
    best_l = 0
    l = 0

    for r, ch in enumerate(s):
        need[ch] = need.get(ch, 0) - 1
        if need[ch] >= 0:
            missing -= 1

        if missing == 0:
            # Drop surplus characters from the left.
            while need.get(s[l], 0) < 0:
                need[s[l]] += 1
                l += 1

            if r - l + 1 < best_len:
                best_len = r - l + 1
                best_l = l

            # Remove the left character to keep searching for shorter windows.
            lc = s[l]
            need[lc] += 1
            if need[lc] > 0:
                missing += 1
            l += 1

    return s[best_l:best_l + best_len] if best_len <= len(s) else ''
