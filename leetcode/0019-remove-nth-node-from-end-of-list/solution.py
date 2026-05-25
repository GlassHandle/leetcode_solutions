# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        k=head
        x=head
        while n>0 and x!=None:
            x=x.next
            n-=1
        if x==None and n==0:
            return head.next
        elif x==None:
            return head
        while x.next!=None:
            x=x.next
            k=k.next
        k.next=k.next.next
        return head