# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        x=ListNode()
        z=x
        while list1!=None and list2!=None:
            if list1.val<list2.val:
                z.next=list1
                z=z.next
                list1=list1.next
            else:
                z.next=list2
                z=z.next
                list2=list2.next
        while list1!=None:
            z.next=list1
            z=z.next
            list1=list1.next
        while list2!=None:
            z.next=list2
            z=z.next
            list2=list2.next
        return x.next