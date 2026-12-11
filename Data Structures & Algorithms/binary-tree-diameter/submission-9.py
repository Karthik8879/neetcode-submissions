# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        leftHeight = self.heightHelper(root.left)
        rightHeight = self.heightHelper(root.right)
        throughRoot = leftHeight + rightHeight
        leftDiameter = self.diameterOfBinaryTree(root.left)
        rightDiameter = self.diameterOfBinaryTree(root.right)
        withoutRoot = max(leftDiameter, rightDiameter)
        return max(throughRoot, withoutRoot)

        
    def heightHelper(self, root:Optinoal[TreeNode]) -> int:
        if not root:
            return 0
        left = self.heightHelper(root.left)
        right = self.heightHelper(root.right)
        return 1 + max(left, right)