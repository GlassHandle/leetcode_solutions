class Solution:
    def convert(self, s: str, numRows: int) -> str:
        l=[]
        if numRows==1 or numRows>len(s):
            return s
        for i in range(0,numRows):
            l.append([])
        k=0
        m=0
        b=True
        while k<len(s):
            l[m].append(s[k])
            if b==True:
                m+=1
            else:
                m-=1
            if m+1==numRows:
                b=False
            elif m==0:
                b=True
            k+=1
        ans=""
        for i in l:
            ans+="".join(i)
        return ans