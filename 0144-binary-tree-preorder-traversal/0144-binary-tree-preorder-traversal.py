# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def f(self,root:TreeNode|None,res:List[int]):
        if root==None:
            return
        res.append(root.val)
        self.f(root.left,res)
        self.f(root.right,res)
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        res=[]
        self.f(root,res)
        return res