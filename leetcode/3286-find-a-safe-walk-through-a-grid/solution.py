class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        stack=deque([(0,0)])
        level=0 if grid[0][0]==0 else 1
        visited=set()
        visited.add((0,0))
        while stack and level<health:
            stack2=deque([])
            while stack:
                i,j=stack.popleft()
                if i==len(grid)-1 and j==len(grid[0])-1:
                    return True
                if i+1<len(grid) and (i+1,j) not in visited:
                    visited.add((i+1,j))
                    if grid[i+1][j]==1:
                        stack2.append((i+1,j))
                    else:
                        stack.append((i+1,j))
                if i-1>=0 and (i-1,j) not in visited:
                    visited.add((i-1,j))
                    if grid[i-1][j]==1:
                        stack2.append((i-1,j))
                    else:
                        stack.append((i-1,j))
                if j+1<len(grid[0]) and (i,j+1) not in visited:
                    visited.add((i,j+1))
                    if grid[i][j+1]==1:
                        stack2.append((i,j+1))
                    else:
                        stack.append((i,j+1))
                if j-1>=0 and (i,j-1) not in visited:
                    visited.add((i,j-1))
                    if grid[i][j-1]==1:
                        stack2.append((i,j-1))
                    else:
                        stack.append((i,j-1))
            level+=1
            stack=stack2
        return False