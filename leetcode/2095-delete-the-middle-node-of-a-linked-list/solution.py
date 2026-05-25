# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow=head
        if head.next!=None:
            fast=head.next.next
        else:
            return None
        while fast!=None and fast.next!=None:
            fast=fast.next.next
            slow=slow.next
        if slow.next!=None:
            slow.next=slow.next.next
        else:
            slow.next=None
        return head