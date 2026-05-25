class Solution:
    def mostFrequent(self, nums: List[int], key: int) -> int:
        a=defaultdict(int)
        for i in range(0,len(nums)-1):
            if nums[i]==key:
                a[nums[i+1]]+=1
        return max(a,key=a.get)