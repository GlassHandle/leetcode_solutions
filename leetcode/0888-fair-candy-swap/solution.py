class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        sum_a=sum(aliceSizes)
        sum_b=sum(bobSizes)
        target=(sum_b-sum_a)//2
        b=set(bobSizes)
        for i in aliceSizes:
            if target+i in b:
                return [i,target+i]