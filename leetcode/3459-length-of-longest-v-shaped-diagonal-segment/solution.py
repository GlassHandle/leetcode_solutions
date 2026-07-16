class Solution:
    def lenOfVDiagonal(self, grid: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i,j,direc,turned):
            a=0
            if direc==0:
                goto1=1
                goto2=1
            elif direc==1:
                goto1=1
                goto2=-1
            elif direc==2:
                goto1=-1
                goto2=1
            else:
                goto1=goto2=-1
            if -1<i+goto1<len(grid) and -1<j+goto2<len(grid[0]):
                if abs(grid[i][j]-grid[i+goto1][j+goto2])==2:
                    a=helper(i+goto1,j+goto2,direc,turned)
            if turned:
                return a+1
            b=0
            if -1<i+goto2<len(grid) and -1<j-goto1<len(grid[0]):
                if not turned and abs(grid[i][j]-grid[i+goto2][j-goto1])==2:
                    b=helper(i+goto2,j-goto1,turn[direc],True)
            return max(a,b)+1
        ans=0
        turn=[1,3,0,2] 
        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):
                if grid[i][j]==1:
                    a=0
                    if i+1<len(grid) and j+1<len(grid[0]) and grid[i+1][j+1]==2:
                        a=helper(i+1,j+1,0,False)
                    b=0
                    if i+1<len(grid) and j-1>=0 and grid[i+1][j-1]==2:
                        b=helper(i+1,j-1,1,False)
                    c=0
                    if i-1>=0 and j+1<len(grid[0]) and grid[i-1][j+1]==2:
                        c=helper(i-1,j+1,2,False)
                    d=0
                    if i-1>=0 and j-1>=0 and grid[i-1][j-1]==2:
                        d=helper(i-1,j-1,3,False)
                    ans=max(max(a,b,c,d)+1,ans)
        return ans