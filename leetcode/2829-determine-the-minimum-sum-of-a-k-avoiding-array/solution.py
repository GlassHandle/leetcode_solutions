class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        ans=[]
        num=1
        while len(ans)<n:
            if k-num not in ans:
                ans.append(num)
            num+=1
        return sum(ans)