# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return
        l1=head
        l2=head.next
        join=l2
        while l2 and l2.next:
            l1.next=l1.next.next
            l2.next=l2.next.next
            l1=l1.next
            l2=l2.next
        l1.next=join
        return head