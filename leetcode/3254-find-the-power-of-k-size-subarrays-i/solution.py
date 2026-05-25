class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        ans=[]
        sld=k-1
        for i in range(k - 1):  
            if nums[i + 1] -nums[i]!= 1:
                sld=k-1
            else:
                sld-=1
        if sld == 0:
            ans.append(nums[k-1])
        else:
            ans.append(-1)
        for i in range(k,len(nums)):
            if nums[i]-nums[i-1]!=1:
                sld=k-1
            else:
                sld-=1 if sld>0 else 0 
            if sld==0:
                ans.append(nums[i])
            else:
                ans.append(-1)
        return ans