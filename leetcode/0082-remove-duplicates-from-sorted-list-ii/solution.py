# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy=ListNode(0)
        temp=dummy
        while head!=None and head.next!=None:
            if head.val==head.next.val:
                num=head.val
                while head and head.val==num:
                    head=head.next
            else:
                temp.next=head
                temp=temp.next
                head=head.next
        temp.next=head
        return dummy.next