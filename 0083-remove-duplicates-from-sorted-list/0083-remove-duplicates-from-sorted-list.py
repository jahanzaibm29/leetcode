# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
            new = ListNode(0)
            newHead = new
            node = head
            while node:
                if node.next and node.val == node.next.val:
                    print("same")
                else:
                    print(node.val)
                    n = ListNode(node.val)
                    newHead.next = n
                    newHead = newHead.next
                node = node.next
            return new.next
