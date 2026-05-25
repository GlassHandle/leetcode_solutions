class Solution:
    def numPairsDivisibleBy60(self, time: List[int]) -> int:
        up=[]
        for i in time:
            up.append(i%60)
        up=Counter(up)
        ans=(up[0]*(up[0]-1))//2
        ans+=(up[30]*(up[30]-1))//2
        for i in range(1, 30):
            ans+=up[i]*up[60 - i]
        return ans