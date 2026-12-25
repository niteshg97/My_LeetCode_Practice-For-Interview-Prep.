class Solution:
    def numTimesAllBlue(self, flips: List[int]) -> int:
        max_flipped = 0
        ans = 0
        for i, bulb in enumerate(flips):
            max_flipped = max(max_flipped, bulb)
            # alll bulbs from 1 to i + 1 are ON
            if max_flipped == i + 1:
                ans += 1

        return ans

        