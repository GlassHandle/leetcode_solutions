class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        ans=nums[0]+nums[1]+nums[2]
        for i in range(len(nums)):
            if i > 0 and nums[i]==nums[i - 1]:
                continue
            left, right = i + 1, len(nums) - 1
            while left < right:
                s =nums[i] + nums[left] + nums[right]
                if s < target:
                    if abs(target-s)<abs(target-ans):
                        ans=s
                    left += 1
                elif s > target:
                    if abs(target-s)<abs(target-ans):
                        ans=s
                    right -= 1
                else:
                    return s
        return ans