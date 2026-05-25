class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        else:
            b=str(x)
            b=b[::-1]
            b=int(b)
            if b==x:
                return True
            else:
                return False