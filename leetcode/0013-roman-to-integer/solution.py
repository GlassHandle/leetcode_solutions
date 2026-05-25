class Solution:
    def romanToInt(self, s: str) -> int:
        num=0
        l=0
        b=len(s)
        s+=" "
        while l<b:
            if s[l]=='M':
                num+=1000
                l+=1
            elif s[l]=='C' and s[l+1]=='M':
                num+=900
                l+=2
            elif s[l]=='D':
                num+=500
                l+=1
            elif s[l]=='C' and s[l+1]=='D':
                num+=400
                l+=2
            elif s[l]=='C':
                num+=100
                l+=1
            elif s[l]=='X' and s[l+1]=='C':
                num+=90
                l+=2
            elif s[l]=='L':
                num+=50
                l+=1
            elif s[l]=='X' and s[l+1]=='L':
                num+=40
                l+=2
            elif s[l]=='X':
                num+=10
                l+=1
            elif s[l]=='I' and s[l+1]=='X':
                num+=9
                l+=2
            elif s[l]=='V':
                num+=5
                l+=1
            elif s[l]=='I' and s[l+1]=='V':
                num+=4
                l+=2
            elif s[l]=="I":
                num+=1
                l+=1
        return num