
class Solution:
    def hasPathSum(self, root, targetSum):
        if root is None:
            return False

        targetSum -= root.val

        # Check if current node is a leaf
        if root.left is None and root.right is None:
            return targetSum == 0

        return (self.hasPathSum(root.left, targetSum) or
                self.hasPathSum(root.right, targetSum))
