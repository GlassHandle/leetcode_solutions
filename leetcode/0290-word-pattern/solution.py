from collections import defaultdict
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s=s.split(" ")
        if len(s)!=len(pattern):
            return False
        ans=defaultdict()
        for i,word in enumerate(pattern):
            if word not in ans:
                if s[i] in ans.values():
                    return False
                ans[word]=s[i]
            elif ans[word]!=s[i]:
                return False
        return True