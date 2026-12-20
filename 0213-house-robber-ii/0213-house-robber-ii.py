class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        def rob_linear(start, end):
            rob1, rob2 = 0, 0
            for i in range(start, end):
                temp = max(nums[i] + rob1, rob2)
                rob1 = rob2
                rob2 = temp
            return rob2
            
        return max(rob_linear(0, len(nums) - 1), rob_linear(1, len(nums)))     