class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        m, n = len(grid), len(grid[0])
        k = len(pattern)
        horizontal = "".join(
            grid[r][c] for r in range(m) for c in range(n)
        )
        vertical = "".join(
            grid[r][c] for c in range(n) for r in range(m)
        )
        lps = [0] * k
        j = 0

        for i in range(1, k):
            while j > 0 and pattern[i] != pattern[j]:
                j = lps[j - 1]
            if pattern[i] == pattern[j]:
                j += 1

            lps[i] = j
        def get_coverage(text):
            size = len(text)
            diff = [0] * (size + 1)
            j = 0
            for i in range(size):

                while j > 0 and text[i] != pattern[j]:
                    j = lps[j - 1]

                if text[i] == pattern[j]:
                    j += 1
                if j == k:
                    start = i - k + 1

                    diff[start] += 1
                    diff[i + 1] -= 1
                    j = lps[j - 1]
            coverage = [False] * size
            curr = 0
            for i in range(size):
                curr += diff[i]
                coverage[i] = curr > 0

            return coverage
        h_cover = get_coverage(horizontal)
        v_cover = get_coverage(vertical)
        ans = 0
        for r in range(m):
            for c in range(n):
                h_index = r * n + c
                v_index = c * m + r
                if h_cover[h_index] and v_cover[v_index]:
                    ans += 1
        return ans
