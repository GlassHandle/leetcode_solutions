from collections import deque
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        count=0
        arr=deque([])
        i=0
        while i<len(nums) and count<k:
            if nums[i]==0:
                count+=1
            arr.append(nums[i])
            i+=1
        ans=len(arr)
        for j in range(i,len(nums)):
            if nums[j]==0:
                arr.append(nums[j])
                while len(arr)>=1 and arr[0]!=0:
                    arr.popleft()
                arr.popleft()
                ans=max(len(arr),ans)
            else:
                arr.append(nums[j])
                ans=max(len(arr),ans)
        return ans