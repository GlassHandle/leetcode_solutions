# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        a=ListNode()
        b=a
        g=0
        head=head.next
        while head!=None:
            if head.val==0:
                b.next=ListNode(g)
                b=b.next
                g=0
            else:
                g+=head.val
            head=head.next
        return a.next