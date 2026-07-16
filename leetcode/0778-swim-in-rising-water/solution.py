class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        def bfs(val):
            if val<grid[0][0]:
                return False
            stack=[(0,0)]
            visited=set()
            while stack:
                x=stack.pop()
                if x in visited:
                    continue
                visited.add(x)
                if x==(len(grid)-1,len(grid[0])-1):
                    return True
                if x[0]-1>-1 and grid[x[0]-1][x[1]]<=val:
                    stack.append((x[0]-1,x[1]))
                if x[0]+1<len(grid) and grid[x[0]+1][x[1]]<=val:
                    stack.append((x[0]+1,x[1]))
                if x[1]-1>-1 and grid[x[0]][x[1]-1]<=val:
                    stack.append((x[0],x[1]-1))
                if x[1]+1<len(grid[0]) and grid[x[0]][x[1]+1]<=val:
                    stack.append((x[0],x[1]+1))
            return False
        a=0
        b=len(grid)*len(grid)
        ans=b
        while a<=b:
            mid=a+(b-a)//2
            if bfs(mid):
                ans=mid
                b=mid-1
            else:
                a=mid+1
        return ans