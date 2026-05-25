# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        l=0
        temp=head
        while temp:
            l+=1
            temp=temp.next
        temp=head
        f=0
        s=0
        curr=0
        while temp:
            curr+=1
            if curr==k:
                f=temp
            if curr==l-k+1:
                s=temp
            temp=temp.next
        f.val,s.val=s.val,f.val
        return head