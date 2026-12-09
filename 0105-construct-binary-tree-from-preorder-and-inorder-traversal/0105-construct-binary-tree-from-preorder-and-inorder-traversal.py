class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:
        inorder_idx = {val: i for i, val in enumerate(inorder)}
        preorder_iter = iter(preorder)

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            root_val = next(preorder_iter)
            root = TreeNode(root_val)
            mid = inorder_idx[root_val]
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(inorder) - 1)