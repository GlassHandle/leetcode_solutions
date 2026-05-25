import math
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        x=head
        while x!=None and x.next!=None:
            b=math.gcd(x.val,x.next.val)
            l=x.next
            x.next=ListNode(b)
            x.next.next=l
            x=x.next.next
        return head