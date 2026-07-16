class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:
        def helper():
            a=defaultdict(list)
            for i in roads:
                a[i[0]].append((i[1],i[2]))
                a[i[1]].append((i[0],i[2]))
            return a
        x=helper()
        stack=[1]
        ans=float('inf')
        visited=set()
        while stack:
            stack2=[]
            for i in stack:
                for j in x[i]:
                    ans=min(ans,j[1])
                    if j[0] not in visited:
                        stack2.append(j[0])
                        visited.add(j[0])
            stack=stack2
        return ans