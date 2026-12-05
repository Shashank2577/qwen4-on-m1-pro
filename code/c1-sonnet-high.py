from collections import Counter


def min_window(s: str, t: str) -> str:
    """Return the shortest, leftmost substring of s covering all characters of t."""
    if not t or len(t) > len(s):
        return ''

    # need[c] > 0: the window still lacks c; need[c] < 0: it has a surplus of c
    need = dict(Counter(t))
    missing = len(t)
    left = 0
    best_start = 0
    best_len = len(s) + 1

    for right, ch in enumerate(s):
        if ch in need:
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1

        if missing:
            continue

        # Shrink from the left while the window remains valid
        while True:
            c = s[left]
            if c in need:
                if need[c] == 0:
                    break
                need[c] += 1
            left += 1

        # Strict comparison keeps the leftmost of equally short windows
        length = right - left + 1
        if length < best_len:
            best_start, best_len = left, length

        # Drop the leftmost required character and search for the next window
        need[s[left]] += 1
        missing = 1
        left += 1

    if best_len > len(s):
        return ''
    return s[best_start:best_start + best_len]
