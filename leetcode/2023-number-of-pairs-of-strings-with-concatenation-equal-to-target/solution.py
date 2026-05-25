class Solution:
    def numOfPairs(self, nums: List[str], target: str) -> int:
        count = Counter(nums)
        ans=0
        for a in nums:
            if target.startswith(a):
                b=target[len(a):]
                if b in count:
                    ans+=count[b]
                    if a==b:
                        ans-=1
        return ans