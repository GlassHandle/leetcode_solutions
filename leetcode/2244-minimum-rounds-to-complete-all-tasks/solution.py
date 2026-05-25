from collections import Counter
class Solution:
    def minimumRounds(self, tasks: List[int]) -> int:
        tasks=Counter(tasks)
        ans=0
        for i in tasks.values():
            if 1==i:
                return -1
            if i%3==0:
                ans+=i//3
            else:
                ans+=(i//3)+1
        return ans