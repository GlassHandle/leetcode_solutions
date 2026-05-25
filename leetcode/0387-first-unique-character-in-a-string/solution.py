from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        a=Counter(s)
        for i in a.keys():
            if a[i]==1:
                return s.find(i)
        return -1