# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current =dummy
        carry =0
        node=0
        while l1 and l2:
            if l1.val+l2.val+carry> 9:
                node=ListNode((l1.val+l2.val+carry) % 10)
                print(node.val)
                current.next = node
                carry=1
            else:
                node = ListNode(l1.val+l2.val)
                if carry:
                    node.val += carry
                    carry=0    
                current.next = node
            l1 = l1.next
            l2=l2.next
            current=node
        while l1:
            if l1.val+carry>9:
                node=ListNode((l1.val+carry) % 10)
                current.next = node
                carry=1
            else:
                node=ListNode(l1.val+carry)
                current.next = node
                carry=0       
            l1 = l1.next
            current = node
        while l2:
            if l2.val+carry>9:
                node=ListNode((l2.val+carry) % 10)
                current.next = node
                carry=1
            else:
                node=ListNode(l2.val+carry)
                current.next = node
                carry=0       
            l2 = l2.next
            current = node
        if carry:
            node=ListNode(carry)
            current.next=node
            current=node

        return dummy.next 
