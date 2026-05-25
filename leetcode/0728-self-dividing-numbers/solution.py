class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        b=[]
        for i in range(left,right+1):
            l=str(i)
            try:
                for j in range(0,len(l)):
                    if i % int(l[j]) !=0:
                        break
                    if j==len(l)-1:
                        b.append(i)
            except:
                pass
        return b