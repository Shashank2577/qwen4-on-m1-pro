from collections import Counter

def min_window(s: str, t: str) -> str:
    if not t or len(t) > len(s):
        return ''
    need = Counter(t)
    missing = len(t)
    left = 0
    best_start = 0
    best_len = len(s) + 1
    for right, ch in enumerate(s):
        if ch in need:
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
        if missing == 0:
            # Shrink from the left while the window stays valid.
            while True:
                c = s[left]
                if c in need:
                    if need[c] == 0:
                        break
                    need[c] += 1
                left += 1
            length = right - left + 1
            # The strict comparison keeps the leftmost of equally short windows.
            if length < best_len:
                best_len = length
                best_start = left
            # Drop the leftmost required character and look for the next window.
            need[s[left]] += 1
            missing += 1
            left += 1
    return s[best_start:best_start + best_len] if best_len <= len(s) else ''
