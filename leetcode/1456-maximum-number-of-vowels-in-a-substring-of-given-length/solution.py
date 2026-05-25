class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        count=0
        v=set('aeiou')
        for i in range(0,k):
            if s[i] in v:
                count+=1
        ans=count
        for i in range(k,len(s)):
            if s[i] in v:
                count+=1
            if s[i-k] in v:
                count-=1
            ans=max(count,ans)
        return ans