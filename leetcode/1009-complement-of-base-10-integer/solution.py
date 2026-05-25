class Solution:
    def bitwiseComplement(self, n: int) -> int:
        l=bin(n).replace("0b","")
        b=""
        for i in range(0,len(l)):
            if l[i]=="1":
                b+="0"
            else:
                b+="1"
        return int(b,2)