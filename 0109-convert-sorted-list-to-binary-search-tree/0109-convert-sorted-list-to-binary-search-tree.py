class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        self.curr = head

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            mid = (left + right) // 2
            left_child = build(left, mid - 1)

            node = TreeNode(self.curr.val)
            self.curr = self.curr.next
            node.left = left_child
            node.right = build(mid + 1, right)
            return node

        return build(0, length - 1)
        