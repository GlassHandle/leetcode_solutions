class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        x=ListNode()
        z=x
        carry=0
        while l1!=None or l2!=None or carry:
            n1=l1.val if l1 else 0
            n2=l2.val if l2 else 0
            s=n1+n2+carry
            if s<10:
                z.next=ListNode(s)
                carry=0
            else:
                carry=s//10
                z.next=ListNode(s%10)
            z=z.next
            l1=l1.next if l1 else None
            l2=l2.next if l2 else None
        return x.next