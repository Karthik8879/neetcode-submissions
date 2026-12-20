# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Custom:
    height = 0
    diameter = 0
    def __init__(self, height, diameter):
        self.height = height
        self.diameter = diameter
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.helper(root).diameter
    
    def helper(self, root) -> Custom:
        if not root:
            return Custom(0, 0)
        left = self.helper(root.left)
        right = self.helper(root.right)
        height = 1 + max(left.height, right.height)
        diameter = max(left.diameter, right.diameter, left.height+right.height)
        return Custom(height, diameter)