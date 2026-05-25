from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        ans=list(Counter(arr).values())
        return len(ans)==len(set(ans))