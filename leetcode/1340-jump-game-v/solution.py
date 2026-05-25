class Solution:
    def maxJumps(self, arr: List[int], d: int) -> int:
        @lru_cache(None)
        def helper(curr):
            ans=0
            for i in range(curr-1,max(curr-d-1,-1),-1):
                if arr[i]<arr[curr]:
                    ans=max(ans,helper(i)+1)
                else:
                    break
            for i in range(curr+1,min(curr+d+1,len(arr))):
                if arr[i]<arr[curr]:
                    ans=max(ans,helper(i)+1)
                else:
                    break
            return ans
        def start():
            ans=0
            for i in range(0,len(arr)):
                ans=max(ans,helper(i)+1)
            return ans
        return start()