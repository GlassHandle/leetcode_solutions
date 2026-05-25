# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        if head==None or head.next==None:
            return head
        temp1=head
        temp2=head.next
        ans=temp2
        prev = None
        while temp2:
            temp3 = temp2.next
            temp2.next = temp1
            if prev:
                prev.next = temp2
            if temp3 is None or temp3.next is None:
                temp1.next = temp3
                break
            temp1.next = temp3.next
            prev = temp1
            temp1 = temp3
            temp2 = temp3.next
        return ans