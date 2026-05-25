class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        def fect(n):
            if n==0:
                return 1
            else:
                return n*fect(n-1)
        return [fect(rowIndex)//(fect(i)*fect(rowIndex-i)) for i in range(0,rowIndex+1) ]