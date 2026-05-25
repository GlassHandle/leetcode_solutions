class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ar=[]
        max=0
        for i in range(len(arr)-1,0,-1):
            if arr[i]>max:
                max=arr[i]
            ar.append(max)
        ar=ar[::-1]
        ar.append(-1)
        return ar