class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        ans=0
        curr=gas[0]
        for i in range(0,len(gas)):
            curr+=-cost[i]
            if curr<0:
                ans=i+1
                curr=gas[(i+1)%len(gas)]
                continue
            curr+=gas[(i+1)%len(gas)]
        if sum(gas)<sum(cost):
            return -1
        return ans