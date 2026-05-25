class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        ans=0
        dia=0
        for i in dimensions:
            temp=sqrt(i[0]*i[0]+i[1]*i[1])
            if dia<=temp:
                if dia==temp:
                    ans=max(i[1]*i[0],ans)
                else:
                    ans=i[1]*i[0]
                dia=temp
        return ans