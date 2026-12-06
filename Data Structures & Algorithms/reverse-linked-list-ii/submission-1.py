# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        
        index = 1
        curr = head
        prev = None
        while index < left:
            prev = curr
            curr = curr.next
            index += 1
        start = curr
        before = prev
        while index <= right:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
            index+=1

        start.next = curr
        if left > 1:
            before.next = prev

        return prev if left == 1 else head