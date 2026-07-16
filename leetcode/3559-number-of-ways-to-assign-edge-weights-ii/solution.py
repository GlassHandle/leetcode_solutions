class Solution:
    def assignEdgeWeights(self, edges: List[List[int]], queries: List[List[int]]) -> List[int]:
        def lca(n1,n2):
            i=l.bit_length()
            diff=depth[n2]-depth[n1]
            if diff<0:
                diff=-diff
                n1,n2=n2,n1
            for j in range(i):
                if diff&(1<<j):
                    n2=dp[n2-1][j]
            i-=1
            if n1==n2:
                return n1
            while i>-1 and dp[n1-1][i]==dp[n2-1][i]:
                i-=1
            if i==-1:
                return dp[n1-1][0]
            return lca(dp[n1-1][i],dp[n2-1][i])
        def findparent():
            a=defaultdict(int)
            for i in edges:
                if i[0]<i[1]:
                    a[i[1]]=i[0]
                else:
                    a[i[0]]=i[1]
            return a
        edges.sort()
        a=findparent()
        a[1]=-1
        l=len(a.keys())
        dp=[[0 for _ in range(l.bit_length())] for _ in range(l)]
        for i in a.keys():
            dp[i-1][0]=a[i]
        for i in range(1,l.bit_length()):
            for j in range(1,len(dp)):
                p = dp[j][i-1]
                if p != -1:
                    dp[j][i] = dp[p-1][i-1]
                else:
                    dp[j][i] = -1
        ans=[]
        depth=defaultdict(int)
        depth[1]=0
        for i in a.keys():
            if i==1:
                continue
            depth[i]=depth[a[i]]+1
        print(depth)
        for i in range(len(queries)):
            n1=queries[i][0]
            n2=queries[i][1]
            x=lca(n1,n2)
            print(depth[n1],depth[n2],depth[x])
            dist=depth[n1]+depth[n2]-2*depth[x]
            if dist==0:
                ans.append(0)
            else:
                ans.append(pow(2, dist-1, 10**9+7))
        return ans 