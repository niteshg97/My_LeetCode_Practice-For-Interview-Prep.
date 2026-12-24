
class Solution:
    def countDigitOne(self, n: int) -> int:
        ans = 0
        digit = 1
        while digit <= n:
            high = n // (digit * 10)
            current = (n // digit) % 10
            low = n % digit
            if current == 0:
                ans += high * digit
            elif current == 1:
                ans += high * digit + low + 1
            else:
                ans += (high + 1) * digit
            digit *= 10

        return ans
