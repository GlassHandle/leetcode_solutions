from collections import Counter
class Solution:
    def frequencySort(self, s: str) -> str:
        s=Counter(s)
        ans=[]
        for i in s.keys():
            ans.append([s[i],i])
        ans.sort(reverse=True)
        final=""
        for i in ans:
            final+=(i[1]*i[0])
        return final