class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if len(set(nums))==len(nums):
            return False
        x=0
        for i in range(0,len(nums)-1):
            print(nums[i])
            if i>len(nums)-k-1:
                    x+=1
            for j in range(i+1,i+k+1-x):
                print(nums[j])
                if nums[i]==nums[j]:
                    return True
                
        return False