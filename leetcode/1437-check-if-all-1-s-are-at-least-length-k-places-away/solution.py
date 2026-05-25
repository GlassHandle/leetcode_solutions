class Solution:
    def kLengthApart(self, nums: List[int], k: int) -> bool:
        n=k
        for i in nums:
            if i==1:
                if n<k:
                    return False
                n=0
            else:
                n+=1
        return True