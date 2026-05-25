class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:
        def cando(i):
            if i>len(arr)-1 or i<0 or visited[i]==True:
                return False
            if arr[i]==0:
                return True
            visited[i]=True
            return cando(i+arr[i]) or cando(i-arr[i])
        visited=[False]*len(arr)
        return cando(start)            
            
