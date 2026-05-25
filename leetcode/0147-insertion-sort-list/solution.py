# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        dummy = ListNode(0)
        dummy.next = head
        temp1 = head.next
        head.next = None
        while temp1 is not None:
            temp = temp1.next
            temp2 = dummy.next
            prev2 = dummy
            while temp2 is not None and temp2.val < temp1.val:
                prev2 = temp2
                temp2 = temp2.next
            temp1.next = temp2
            prev2.next = temp1
            temp1 = temp

        return dummy.next