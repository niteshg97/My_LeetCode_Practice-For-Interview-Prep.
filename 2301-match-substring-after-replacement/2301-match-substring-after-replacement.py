
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # Store all allowed direct replacementsss.
        allowed = set()
        for old, new in mappings:
            allowed.add((old, new))
        n = len(s)
        m = len(sub)
        # try every possible window of length m.....
        for i in range(n - m + 1):
            j = 0
            while j < m:
                original = sub[j]
                current = s[i + j]
                if original != current and (original, current) not in allowed:
                    break
                j += 1
            if j == m:
                return True

        return False
    