class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums=sorted(nums)
        l=0
        m=len(nums)
        if m<40:
            for i in range(0,m):
                if i != nums[i]:
                    return i
            return m
        else:
            x=0
            while x<m-40:
                if nums[x+40]!=x+40:
                    for i in range(x,x+40):
                        if nums[i]!= i:
                            return i
                x+=40
            for i in range(x,m):
                if nums[i]!=i:
                    return i 
            return m