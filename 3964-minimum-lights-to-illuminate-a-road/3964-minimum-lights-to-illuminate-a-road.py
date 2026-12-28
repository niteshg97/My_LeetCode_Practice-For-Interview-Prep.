class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1
        ans = 0
        coverage = 0
        for i in range(n):
            coverage += diff[i]
            if coverage == 0:
                ans += 1
                coverage = 1
                diff[min(i + 3, n)] -= 1

        return ans
