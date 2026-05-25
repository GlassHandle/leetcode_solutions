class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        a=[1]
        b=[1,1]
        l=[]
        for i in range(0,numRows):
            l.append(a)
            a=b
            c=[]
            for i in range(0,len(b)-1):
                c.append(b[i]+b[i+1])
            b=[1]+c+[1]
        return l