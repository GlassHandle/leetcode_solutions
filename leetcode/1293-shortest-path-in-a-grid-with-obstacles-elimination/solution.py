class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:
        m,n=len(grid),len(grid[0])
        stack=deque([(0,0,0)])
        visited={(0,0,0)}
        level=0
        while stack:
            for _ in range(len(stack)):
                i,j,used=stack.popleft()
                if i==m-1 and j==n-1:
                    return level
                for ni,nj in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=ni<m and 0<=nj<n:
                        new_used=used+grid[ni][nj]
                        if new_used<=k and (ni,nj,new_used) not in visited:
                            visited.add((ni,nj,new_used))
                            stack.append((ni,nj,new_used))
            level+=1
        return -1