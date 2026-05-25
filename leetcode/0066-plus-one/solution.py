class Solution:
    def plusOne(self, digits: List[str]) -> List[str]:
        st=""
        for i in digits:
            st+=str(i)
        st=int(st)
        st+=1
        st=str(st)
        s=[]
        for i in st:
            s.append(int(i))
        return s