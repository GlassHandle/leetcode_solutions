class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        ans=[]
        def helper(target,temp,index):
            if target==0:
                ans.append(temp[:])
                return True
            if target<0:
                return False
            j=index
            for i in candidates[index:]:
                helper(target-i,temp+[i],j)
                j+=1
        helper(target,[],0)
        return ans