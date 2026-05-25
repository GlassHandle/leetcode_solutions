class Solution:
    def smallestPalindrome(self, s: str) -> str:
        h=[0]*26
        for i in s:
            h[ord(i)-97]+=1
        start=""
        end=""
        for i,j in enumerate(h):
            start+=chr(i+97)*(j//2)
            end+=chr(i+97)*(j//2)
        for i,j in enumerate(h):
            if j%2==1:
                start+=chr(i+97)
        return start+end[::-1]