class Solution:
    def largestGoodInteger(self, num: str) -> str:
        n=999
        while n>=000:
            if n==0:
                if "000" in num:
                    return "000"
            elif str(n) in num:
                return str(n)
            n-=111
        return ""