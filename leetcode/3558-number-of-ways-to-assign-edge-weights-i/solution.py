class Solution:
    def assignEdgeWeights(self, edges: List[List[int]]) -> int:
        def makehash():
            a=defaultdict(list)
            for i in edges:
                a[i[0]].append(i[1])
                a[i[1]].append(i[0])
            return a
        a=makehash()
        stack=[1]
        visited = {1}
        ans=0
        while stack:
            stack2 = []
            for i in stack:
                for node in a[i]:
                    if node not in visited:
                        visited.add(node)
                        stack2.append(node)
            stack=stack2
            ans+=1
        return pow(2,ans-2,1_000_000_007)