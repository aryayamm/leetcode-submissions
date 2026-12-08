# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        ans = TreeNode(preorder[0])
        for i in preorder[1:]:
            cur = ans
            while True:
                if i < cur.val:
                    if cur.left is None:
                        cur.left = TreeNode(i)
                        break
                    else:
                        cur = cur.left
                elif i > cur.val:
                    if cur.right is None:
                        cur.right = TreeNode(i)
                        break
                    else:
                        cur = cur.right
        return ans
