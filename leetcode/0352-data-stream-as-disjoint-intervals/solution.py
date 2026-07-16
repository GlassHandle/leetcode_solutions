class SummaryRanges:

    def __init__(self):
        self.intervals=[0]*100001
        self.maxi=0
    def addNum(self, value: int) -> None:
        self.intervals[value]+=1
        self.intervals[value+1]-=1
        if value>self.maxi:
            self.maxi=value
    def getIntervals(self) -> List[List[int]]:
        ans=[]
        curr=0
        for i in range(self.maxi+2):
            temp=curr
            curr+=self.intervals[i]
            if curr>0 and temp==0:
                ans.append([i,-1])
            if curr==0 and temp>0:
                ans[-1][1]=i-1
        return ans


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()