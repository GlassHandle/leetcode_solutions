class Solution:
    def maxDistance(self, colors: List[int]) -> int:
        if colors[0]!=colors[-1]:
            return len(colors)-1
        m1=0
        m2=len(colors)-1
        while colors[m1]==colors[0]:
            m1+=1
        while colors[m2]==colors[-1]:
            m2-=1
        return max(len(colors)-1-m1,m2)
        