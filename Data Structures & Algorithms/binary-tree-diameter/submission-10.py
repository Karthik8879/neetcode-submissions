# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Custom:
    def __init__(self, height = 0, diameter = 0):
        self.height = height
        self.diameter = diameter

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        return self.helperDiameter(root).diameter
        
    def helperDiameter(self, root:Optional[TreeNode]) -> Custom:
        if not root:
            return Custom(0, 0)
        left = self.helperDiameter(root.left)
        right = self.helperDiameter(root.right)
        height = 1 + max(left.height, right.height)
        diameter = max(
            left.diameter,
            right.diameter,
            left.height + right.height
        )
        return Custom(height, diameter)

    def diameterOfBinaryTree1(self, root: Optional[TreeNode]) -> int:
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