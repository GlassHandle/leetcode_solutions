class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        ans=0
        m=0
        for i,j in rectangles:
            s=min(i,j)
            if s>m:
                ans=1
                m=s
            elif s==m:
                ans+=1
        return ans