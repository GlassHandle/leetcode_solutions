# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap=[]
        counter=0
        for i in lists:
            if i!=None:
                heapq.heappush(heap,(i.val,counter,i))
                counter+=1
        temp=ListNode(0)
        curr=temp
        while heap:
            x,y,z=heapq.heappop(heap)
            curr.next=z
            curr=curr.next
            if z.next!=None:
                z=z.next
                heapq.heappush(heap,(z.val,counter,z))
                counter+=1
        return temp.next