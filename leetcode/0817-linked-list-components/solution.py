# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: Optional[ListNode], nums: List[int]) -> int:
        count=0
        is_comp=False
        while head!=None:
            if head.val in nums:
                if not is_comp:
                    count+=1
                    is_comp=True
            else:
                is_comp=False
            head=head.next
        return count