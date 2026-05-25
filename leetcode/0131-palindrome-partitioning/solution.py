class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def pal(st):
            return st==st[::-1]
        def helper(i,curr):
            if i==len(s):
                ans.append(curr[:])
                return
            for j in range(i,len(s)):
                if pal(s[i:j+1]):
                    helper(j+1,curr+[s[i:j+1]])
            return
        ans=[]
        helper(0,[])
        return ans