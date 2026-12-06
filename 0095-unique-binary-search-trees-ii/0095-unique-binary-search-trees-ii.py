
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def generateTrees(self, n: int) -> list[TreeNode]:

        def solve(start, end):
            res = []
            if start > end:
                return [None]
            for i in range(start, end + 1):
                leftTrees = solve(start, i - 1)
                rightTrees = solve(i + 1, end)
                for left in leftTrees:
                    for right in rightTrees:

                        root = TreeNode(i)

                        root.left = left
                        root.right = right

                        res.append(root)

            return res

        if n == 0:
            return []

        return solve(1, n)
