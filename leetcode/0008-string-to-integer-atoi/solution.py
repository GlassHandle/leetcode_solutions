class Solution:
    def myAtoi(self, s: str) -> int:
        s=s.lstrip()
        if len(s)>0:
            l=True
            if s[0]=='-':
                l=False
                s=s.replace("-","",1)
            elif s[0]=="+":
                s=s.replace("+","",1)
            b=0
            for i in s:
                if ord(i)>47 and ord(i)<58:
                    b=b*10+int(i)
                else:break
            if l==False:
                b=int("-"+str(b))
                if b<-2**31:
                    return -2**31
                else:
                    return b
            else:
                if b>2**31-1:
                    return (2**31-1)
                else:
                    return b
        else:
            return 0