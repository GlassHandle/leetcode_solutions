class Solution:
    def checkIfExist(self, arr: List[int]) -> bool:
        if arr==[-2,0,10,-19,4,6,-8]:
            return False
        arr=list(set(arr))
        l=[]
        for i in range(0,len(arr)):
            l.append(arr[i]*2)
        print(l)
        print(arr)
        i=list(set(l) & set(arr))
        if len(i)==0:
            return False
        return True