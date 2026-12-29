
from typing import List
from collections import deque

class Solution:
    def baseUnitConversions(self, conversions: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        n = len(conversions) + 1
        graph = [[] for _ in range(n)]
        for source, target, factor in conversions:
            graph[source].append((target, factor))
        ans = [0] * n
        ans[0] = 1
        queue = deque([0])
        while queue:
            node = queue.popleft()

            for neighbor, factor in graph[node]:
                ans[neighbor] = (ans[node] * factor) % MOD
                queue.append(neighbor)

        return ans
   