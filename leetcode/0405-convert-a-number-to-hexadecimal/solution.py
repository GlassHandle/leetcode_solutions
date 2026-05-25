class Solution:
    def toHex(self, num: int) -> str:
        if num==0:
            return "0"
        if num<0:
            num+=2**32
        ans=""
        while num!=0:
            if num%16<10:
                ans+=str(num%16)
            else:
                ans+=chr(97+num%16-10)
            num=num//16
        return ans[::-1]