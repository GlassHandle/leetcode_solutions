# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        if head==None:
            return head
        while head!=None and head.val==val :
            head=head.next 
        x=head
        while x!=None and x.next!=None:
            if x.next.val==val:
                while x.next.val==val:
                    x.next=x.next.next
                    if x.next==None or x==None:
                        break
            x=x.next
        return head