# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        a=1
        b=n
        if isBadVersion(b)==True and isBadVersion(b-1)==False:
            return b
        if isBadVersion(a)==True:
            return a
        while True:
            mid=a+ (b-a)//2
            print(mid)
            if isBadVersion(mid)==True and isBadVersion(mid-1)==False:
                return mid
            if isBadVersion(mid)==False:
                a=mid
                print(a)
            else:
                b=mid
                print(b)