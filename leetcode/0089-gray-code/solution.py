class Solution:
    def grayCode(self, n: int) -> List[int]:
        if n==1:
            return [0,1]
        ans=["0","1"]
        for i in range(1,n):
            temp=ans.copy()
            temp.reverse()
            for i in range(len(temp)):
                temp[i]="1"+temp[i]
                ans[i]="0"+ans[i]
            ans=ans+temp
        return [int(x, 2) for x in ans]