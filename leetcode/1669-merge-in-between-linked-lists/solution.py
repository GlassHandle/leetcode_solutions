# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        x=list1
        y=list1
        while a>1 or b>0:
            if a>1:
                x=x.next
                a-=1
            if b>0:
                y=y.next
                b-=1
        x.next=list2
        while list2.next!=None:
            list2=list2.next
        list2.next=y.next
        return list1