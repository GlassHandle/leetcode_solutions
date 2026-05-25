# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        count=0
        ans=[]
        prev=head
        head=head.next
        while head.next:
            if prev.val<head.val and head.next.val<head.val:
                ans.append(count)
            if prev.val>head.val and head.next.val>head.val:
                ans.append(count)
            count+=1
            head=head.next
            prev=prev.next
        if len(ans)<2:
            return [-1,-1]
        a=ans[1]-ans[0]
        for i in range(2,len(ans)):
            a=min(ans[i]-ans[i-1],a)
        return [a,ans[-1]-ans[0]]