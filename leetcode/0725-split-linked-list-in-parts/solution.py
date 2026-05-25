# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        def getlen(head):
            ans = 0
            while head:
                ans += 1
                head = head.next
            return ans
        length = getlen(head)
        group_size = length // k
        bigger_groups = length % k
        result = []
        for _ in range(k):
            part_head = head
            size = group_size + (1 if bigger_groups > 0 else 0)
            bigger_groups -= 1 if bigger_groups > 0 else 0
            for i in range(size - 1):
                if head:
                    head = head.next
            if head:
                temp = head.next
                head.next = None
                head = temp

            result.append(part_head)

        return result