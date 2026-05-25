class Solution:
    def isPalindrome(self, s: str) -> bool:
        b=""
        for i in range(0,len(s)):
            if 96<ord(s[i])<123 or 47<ord(s[i])<58:
                b+=(s[i])
            elif 64<ord(s[i])<91:
                b+=chr(ord(s[i])+32)
        print(b)
        if b[::]==b[::-1]:
            return True
        else:
            return False