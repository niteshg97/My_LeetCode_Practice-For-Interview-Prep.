
class Solution:
    def findIntegers(self, n: int) -> int:
        dp = [0] * 32
        dp[0] = 1
        dp[1] = 2

        for i in range(2, 32):
            dp[i] = dp[i - 1] + dp[i - 2]
        bits = bin(n)[2:]

        ans = 0
        prev = 0
        length = len(bits)

        for i in range(length):
            if bits[i] == '1':
                ans += dp[length - i - 1]
                if prev == 1:
                    return ans

                prev = 1
            else:
                prev = 0
        return ans + 1

        