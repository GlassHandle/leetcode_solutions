class Solution:
    def sumEvenAfterQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        even_sum=0
        for i in range(len(nums)):
            if nums[i]%2==0:
                even_sum+=nums[i]
        ans=[]
        for i in queries:
            if nums[i[1]]%2==0:
                if i[0]%2==1:
                    even_sum-=nums[i[1]]
                    nums[i[1]]+=i[0]
                else:
                    even_sum+=i[0]
                    nums[i[1]]+=i[0]
            else:
                if i[0]%2==1:
                    nums[i[1]]+=i[0]
                    even_sum+=nums[i[1]]
                else:
                    nums[i[1]]+=i[0]
            ans.append(even_sum)
        return ans