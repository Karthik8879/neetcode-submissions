# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Custom:
    def __init__(self, height = 0, isBalanced = True):
        self.height = height
        self.isBalanced = isBalanced


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root).isBalanced
    
    def helper(self, root):
        # base case -> here we are going to be having 0 as the height and isBalanced = True
        if not root:
            return Custom(0, True)
        left = self.helper(root.left)
        right = self.helper(root.right)
        height = 1 + max(left.height, right.height)
        balanced = left.isBalanced and right.isBalanced and abs(left.height - right.height) <= 1
        return Custom(height, balanced)