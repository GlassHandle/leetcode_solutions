class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        l=0
        r=num
        if num==1 or num==0:
            return True
        while r-l>1:
            mid=(l+r)//2
            if l*l==num:
                return True
            elif r*r==num:
                return True
            elif mid*mid==num:
                return True
            else:
                if mid*mid<num:
                    l=mid
                else:
                    r=mid
        return False