# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arr=[]
        dummy = ListNode(0)
        current = dummy
        while head:
            arr.append(head.val)
            head = head.next
        while len(arr)>0:
            current.next = ListNode(arr.pop())
            current = current.next

        return dummy.next