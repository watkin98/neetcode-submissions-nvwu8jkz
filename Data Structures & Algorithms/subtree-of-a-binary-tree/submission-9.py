# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        res = False

        def dfs(node):
            nonlocal res
            if not node or res:
                return

            if node.val == subRoot.val and self.isSameTree(node, subRoot):
                res = True
                return
            
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return res
        
    def isSameTree(self, p, q) -> bool:
        if not p and not q:
            return True
        if p and not q or not p and q:
            return False

        if p.val == q.val:
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else:
            return False