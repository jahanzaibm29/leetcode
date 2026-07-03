# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        length=0
        current=head
        while current:
            length+=1
            current= current.next
        print(length)
        mid = length//2
        for i in range(mid):
            head=head.next
        return head
