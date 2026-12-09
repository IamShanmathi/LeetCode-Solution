class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> Optional[TreeNode]:
        inorder_idx = {val: i for i, val in enumerate(inorder)}

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            root_val = postorder.pop()
            root = TreeNode(root_val)
            mid = inorder_idx[root_val]
            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)
            return root

        return build(0, len(inorder) - 1)
        