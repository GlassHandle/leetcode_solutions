class Solution:
    def minOperationsQueries(self, n: int, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        def lca(n1,n2):
            i=n.bit_length()
            diff=depth[n2]-depth[n1]
            if diff<0:
                diff=-diff
                n1,n2=n2,n1
            for j in range(i):
                if diff&(1<<j):
                    n2=dp[n2][j]
            i-=1
            if n1==n2:
                return n1
            while i>-1 and dp[n1][i]==dp[n2][i]:
                i-=1
            if i==-1:
                return dp[n1][0]
            return lca(dp[n1][i],dp[n2][i])
        def maketree():
            childs=defaultdict(list)
            for i in edges:
                childs[i[0]].append([i[1],i[2]])
                childs[i[1]].append([i[0],i[2]])
            return childs
        parents=[-1]*n
        x=maketree()
        visited=set()
        weights=defaultdict(int)
        visited.add(0)
        stack=[[0,0]] #rooted at 0 at weight 0
        depth=defaultdict(int)
        curr=0
        depth[0]=0
        count_edge=[[0 for _ in range(26)] for _ in range(n)]
        while stack:
            stack2=[]
            for i in stack:
                for k in x[i[0]]:
                    if k[0] not in visited:
                        parents[k[0]]=i[0]
                        visited.add(k[0])
                        weights[k[0]]=k[1]+i[1]
                        stack2.append([k[0],k[1]+i[1]])
                        depth[k[0]]=curr+1
                        tempedge=count_edge[i[0]].copy()
                        tempedge[k[1]-1]+=1
                        count_edge[k[0]]=tempedge
            stack=stack2
            curr+=1
        dp=[[-1 for _ in range(n.bit_length())] for _ in range(n)]
        for i in range(len(parents)):
            dp[i][0]=parents[i]
        for i in range(1,n.bit_length()):
            for j in range(1,n):
                temp=dp[j][i-1]
                if temp==-1:
                    dp[j][i]=-1
                else:
                    dp[j][i]=dp[temp][i-1]
        ans=[]
        for i in queries:
            n1=i[0]
            n2=i[1]
            x=lca(n1,n2)
            bruu=[0]*26
            for i in range(26):
                bruu[i]=count_edge[n1][i]+count_edge[n2][i]-2*count_edge[x][i]
            p=sum(bruu)
            m=max(bruu)
            ans.append(p-m)
        return ans