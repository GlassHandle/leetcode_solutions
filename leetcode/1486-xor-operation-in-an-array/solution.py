class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        ans=start
        for i in range(1,n):
            ans^=(2*i+start)
        return ans