class Solution:
    def addBinary(self, a: str, b: str) -> str:
        int1=int(a,2)
        int2=int(b,2)
        int3=str(bin(int1+int2))
        int3=int3.replace("0b","")
        return int3