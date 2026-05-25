class Solution:
    def addToArrayForm(self, arr: List[int], k: int) -> List[int]:
        i=len(arr)-1
        carry=0
        while k>0 or carry>0:
            add=k%10
            k//=10
            if i>=0:
                arr[i]=(add+arr[i]+carry)
                carry=arr[i]//10
                arr[i]%=10
                i-=1
            else:
                arr=[(carry+add)%10]+arr
                carry=(carry+add)//10
        return arr