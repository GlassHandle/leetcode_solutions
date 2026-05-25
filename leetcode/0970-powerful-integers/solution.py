class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> List[int]:
        ans=set()
        visited=set()
        def help(i,j):
            if (i,j) in visited:
                return
            visited.add((i,j))
            val=x**i+y**j
            if val<=bound:
                ans.add(val)
                if x!=1:
                    help(i+1,j)
                if y!=1:
                    help(i,j+1)
        help(0,0)
        return list(ans)