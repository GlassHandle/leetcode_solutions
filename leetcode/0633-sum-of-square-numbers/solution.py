class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        right=isqrt(c)
        left=0
        while left<=right:
            if left**2+right**2==c:
                return True
            elif left**2+right**2>c:
                right-=1
            else:
                left+=1
        return False