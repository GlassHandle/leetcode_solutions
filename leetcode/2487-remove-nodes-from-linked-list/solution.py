# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def helper(head,i):
            st.append(-1)
            if not head:
                return
            helper(head.next,i+1)
            if head.val>st[i+1]:
                st[i]=head.val
            else:
                st[i]=st[i+1]
        st=[]
        helper(head,0)
        dummy=ListNode(0)
        curr=dummy
        i=0
        while head.next:
            if head.val==st[i]:
                curr.next=head
                curr=curr.next
            head=head.next
            i+=1
        curr.next=head
        return dummy.next