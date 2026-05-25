class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        a=Counter(nums)
        n1=0
        n2=0
        for i in a.values():
            n1+=i//2
            n2+=i%2
        return [n1,n2]