class Solution:
    def isCovered(self, ranges: List[List[int]], left: int, right: int) -> bool:
        l=[0]*(52)
        for i in range(0,len(ranges)):
            l[ranges[i][0]]+=1
            l[ranges[i][1]+1]-=1
        curr=0
        for i,j in enumerate(l):
            curr+=j
            if i>=left and i<=right and curr==0:
                return False
        return True