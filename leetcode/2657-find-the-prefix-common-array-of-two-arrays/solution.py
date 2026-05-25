from collections import defaultdict
class Solution:
    def findThePrefixCommonArray(self, A: List[int], B: List[int]) -> List[int]:
        a=set()
        b=set()
        i=0
        count=0
        ans=[]
        while i<len(A):
            if A[i] in b:
                count+=1
            a.add(A[i])
            if B[i] in a:
                count+=1
            b.add(B[i])
            ans.append(count)
            i+=1
        return ans