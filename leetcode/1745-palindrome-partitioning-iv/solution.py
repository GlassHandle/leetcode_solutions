class Solution:
    def checkPartitioning(self, s: str) -> bool:
        for i in range(1,len(s)-1):
            if s[:i]!=(s[:i])[::-1]:
                continue
            for j in range(len(s)-1,i,-1):
                if s[j:]==(s[j:])[::-1] and s[i:j]==(s[i:j])[::-1]:
                    return True
        return False