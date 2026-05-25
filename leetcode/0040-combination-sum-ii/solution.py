class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans=[]
        candidates.sort()
        def helper(target,temp,index):
            if target==0:
                ans.append(temp[:])
                return
            for i in range(index,len(candidates)):
                if i>index and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>target:
                    break
                helper(target-candidates[i],temp+[candidates[i]],i+1)
        helper(target,[],0)
        return ans