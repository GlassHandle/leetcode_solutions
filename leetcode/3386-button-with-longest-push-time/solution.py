class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        m=events[0][1]
        ans=events[0][0]
        for i in range(1,len(events)):
            d=events[i][1]-events[i-1][1]
            if d>m:
                m=d
                ans=events[i][0]
            elif d==m and ans>events[i][0]:
                ans=events[i][0]
        return ans