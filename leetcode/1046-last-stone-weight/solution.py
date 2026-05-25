class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()
        for i in range(0,len(stones)-1):
            a=stones.pop()
            b=stones.pop()
            stones.append(a-b)
            stones.sort()
        return stones[0]