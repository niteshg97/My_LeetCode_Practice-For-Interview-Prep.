from functools import lru_cache
class Solution:
    def goodIntegers(self, l: int, r: int, k: int) -> int:
        def count(x):
            digits = list(map(int, str(x)))
            n = len(digits)
            @lru_cache(None)
            def dp(pos, prev, tight):
                if pos == n:
                    return 1
                limit = digits[pos] if tight else 9
                total = 0
                for d in range(limit + 1):
                    if prev != -1 and abs(d - prev) > k:
                        continue
                    next_prev = prev
                    if prev != -1 or d != 0:
                        next_prev = d
                    next_tight = tight and (d == limit)
                    total += dp(pos + 1, next_prev, next_tight)
                return total
            return dp(0, -1, True)
        return count(r) - count(l - 1)
