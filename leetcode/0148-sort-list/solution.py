# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head==None or head.next==None:
            return head
        l=[]
        while head!=None:
            l.append(head.val)
            head=head.next
        l=sorted(l)
        x=ListNode(l[0])
        b=x
        for i in range(1,len(l)):
            b.next=ListNode(l[i])
            b=b.next
        return x