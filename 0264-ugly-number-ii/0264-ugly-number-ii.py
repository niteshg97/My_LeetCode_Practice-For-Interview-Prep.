
import heapq

class Solution:
    def nthUglyNumber(self, n: int) -> int:
        heap = [1]
        visited = {1}
        curr = 1
        for _ in range(n):
            curr = heapq.heappop(heap)
            for factor in (2, 3, 5):
                next_num = curr * factor
                if next_num not in visited:
                    heapq.heappush(heap, next_num)
                    visited.add(next_num)
        return curr

        