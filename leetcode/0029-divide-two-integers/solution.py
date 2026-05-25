class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        import math
        if dividend==-2147483648 and divisor==-1:
            return 2147483647
        elif ( dividend>0 and divisor>0 )or (dividend<0 and divisor<0):
            return math.floor(dividend/divisor)
        else:
            return math.ceil(dividend/divisor)