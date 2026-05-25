import sys
sys.set_int_max_str_digits(100000)
class Solution:
    def trailingZeroes(self, n: int) -> int:
        if n==0:
            return 0
        else:
            b=1
            for i in range(2,n+1):
                b*=i
            count=0
            for i in str(b)[::-1]:
                if i=="0":
                    count+=1
                else:
                    return count