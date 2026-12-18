# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        preidx = inidx = 0

        def dfs(limit) :
            nonlocal preidx, inidx 

            if preidx >= len(preorder) :
                return None
            if inorder[inidx] == limit :
                inidx += 1
                return

            root = TreeNode(preorder[preidx])
            preidx += 1
            root.left = dfs(root.val)
            root.right = dfs(limit)

            return root

        return dfs(float('inf'))
