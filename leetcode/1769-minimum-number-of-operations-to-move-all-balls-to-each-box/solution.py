class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        l=[]
        for i in range(0,len(boxes)):
            if boxes[i]=='1':
                l.append(i)
        g=[]
        x=0
        for i in range(0,len(boxes)):
            g.append(x*i-sum(l[0:x])+sum(l[x:])-(len(l)-x)*i)
            if x<len(l) and i==l[x]:
                x+=1
        return g