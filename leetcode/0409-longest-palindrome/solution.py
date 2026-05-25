class Solution:
    def longestPalindrome(self, s: str) -> int:
        a=Counter(s)
        ans=0
        t=False
        for i in a.keys():
            if a[i]%2==0:
                ans+=a[i]
            else:
                ans+=a[i]-1
                t=True
        if t:
            return ans+1
        return ans