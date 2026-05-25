class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        ans=0
        if k>numOnes:
            ans+=numOnes
            k-=numOnes
        else:
            return k
        if k>numZeros:
            k-=numZeros
        else:
            return numOnes
        return numOnes-min(k,numNegOnes)