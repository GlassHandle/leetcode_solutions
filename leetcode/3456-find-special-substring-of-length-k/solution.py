class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        l=[[s[0],0]]
        for i in s:
            if l[-1][0]!=i:
                if l[-1][1]==k:
                    return True
                l.append([i,1])
            else:
                l[-1][1]+=1
        if l[-1][1]==k:
            return True
        return False