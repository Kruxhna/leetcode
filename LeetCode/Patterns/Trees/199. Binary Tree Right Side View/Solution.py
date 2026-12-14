# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        res = []
        q = deque([root])

        while q :

            rightv = None
            lq = len(q)

            for i in range(lq) :
                node = q.popleft()

                if node :
                    rightv = node
                    q.append(node.left)
                    q.append(node.right)
            if rightv :
                res.append(rightv.val)

        return res