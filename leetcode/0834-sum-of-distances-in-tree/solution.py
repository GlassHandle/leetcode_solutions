class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        def dfs(root):
            totv,totc=0,0
            visited.add(root)
            t=False
            for i in childs[root]:
                if i not in visited:
                    t=True
                    valr,chilr=dfs(i)
                    totv+=valr
                    totc+=chilr
            ans[root]=[totv+totc,totc]
            if t==False:
                return 0,1
            return totv+totc,totc+1
        childs=defaultdict(list)
        for i in edges:
            childs[i[0]].append(i[1])
            childs[i[1]].append(i[0])
        visited=set()
        ans=defaultdict(list)
        dfs(0)
        # print(ans)
        stack=[0]
        visited=set()
        while stack:
            stack2=[]
            for i in stack:
                visited.add(i)
                for j in childs[i]:
                    if j not in visited:
                        stack2.append(j)
                        sub=ans[j][1]+1
                        ans[j][0]=ans[i][0]+n-2*sub
            stack=stack2
        ansf=[]
        for i in range(0,n):
            ansf.append(ans[i][0])
        return ansf