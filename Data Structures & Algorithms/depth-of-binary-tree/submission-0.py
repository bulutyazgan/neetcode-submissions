# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        cur = 0
        q = deque([root])
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                nodeLeft = node.left
                nodeRight = node.right
                if nodeLeft:
                    q.append(nodeLeft)
                if nodeRight:
                    q.append(nodeRight)
            cur += 1
        return cur