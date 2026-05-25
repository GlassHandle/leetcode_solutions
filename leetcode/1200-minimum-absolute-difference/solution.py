class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr.sort()
        m=arr[1]-arr[0]
        for i in range(0,len(arr)-1):
            if arr[i+1]-arr[i]<m:
                m=arr[i+1]-arr[i]
        ans=[]
        for i in range(0,len(arr)-1):
            if arr[i+1]-arr[i]==m:
                ans.append([arr[i],arr[i+1]])
        return ans