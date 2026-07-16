class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        @lru_cache(None)
        def dfs(i,j):
            if i==len(key):
                return 0
            j%=len(ring)
            temp1=j
            cost1=0
            while temp1!=j-1:
                if key[i]==ring[temp1]:
                    break
                cost1+=1
                temp1+=1
                temp1%=len(ring)
            temp2=j
            cost2=0
            while temp2!=j+1:
                if key[i]==ring[temp2]:
                    break
                cost2+=1
                temp2-=1
                temp2%=len(ring)
            a=float('inf')
            b=float('inf')
            if temp1==j-1 and key[i]==ring[temp1]:
                a=dfs(i+1,temp1)+cost1+1
            elif key[i]==ring[temp1]:
                a=dfs(i+1,temp1)+cost1+1
            if temp2==j+1 and key[i]==ring[temp2]:
                b=dfs(i+1,temp2)+cost2+1
            elif key[i]==ring[temp2]:
                b=dfs(i+1,temp2)+cost2+1
            return min(a,b)
        return dfs(0,0)