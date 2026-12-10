# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        serial_root = self.seralize(root)
        serial_subroot = self.seralize(subRoot)

        combined_s = serial_subroot + "|" + serial_root

        z_value = self.z_fun(combined_s)
        sub_len = len(serial_subroot)

        for i in range(sub_len + 1 , len(combined_s)) :
            if z_value[i] == sub_len :
                return True
        return False

    def seralize(self, root : Optional[TreeNode]) -> str :
        res = []

        def dfs(node) :
            if node is None :
                res.append("$#")
                return
            res.append("$")
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return "".join(res)

    def z_fun(self, s: str) -> list :
        z = [0]*len(s)
        l,r,n = 0,0,len(s)

        for i in range(1,n) :
            if i <= r :
                z[i] = min(r-i+1, z[i-l])
            while i + z[i] < n and s[z[i]] == s[i + z[i]] :
                z[i] += 1
            
            if i + z[i] - 1 > r :
                l,r = i , i + z[i] - 1 

        return z