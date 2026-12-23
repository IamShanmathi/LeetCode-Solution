class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []
        path = []

        def dfs(node: TreeNode | None, remaining: int) -> None:
            if not node:
                return
            path.append(node.val)
            if not node.left and not node.right and remaining == node.val:
                res.append(path[:])
            else:
                dfs(node.left, remaining - node.val)
                dfs(node.right, remaining - node.val)
            path.pop()

        dfs(root, targetSum)
        return res
        