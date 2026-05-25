# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def check(k, temp):
            ans = 0
            while temp != None:
                ans += 1
                temp = temp.next
                if ans == k:
                    return True
            return False

        def reve(head, temp):
            prev = temp
            curr = head
            while curr != temp:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev 

        if head != None:
            temp = head
            new = None
            prev = None

            while check(k, temp):
                start = temp
                for _ in range(k):
                    temp = temp.next
                rev = reve(start, temp)
                if new is None:
                    new = rev
                if prev:
                    prev.next= rev
                prev = start
            return new
        return head