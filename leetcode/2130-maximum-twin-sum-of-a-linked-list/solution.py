# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        l=[]
        while head!=None:
            l.append(int(head.val))
            head=head.next
        m=0
        g=len(l)
        for i in range(0,g//2):
            s=l[i]+l[g-1-i]
            if s>m:
                m=s
        return m