class Solution:
    def maxDistance(self, s: str, k: int) -> int:
        dist=[0,0]
        m=0
        app=[0,0,0,0]
        for i in s:
            if i=="N":
                dist[0]+=1
                app[0]+=1
            elif i=="S":
                dist[0]-=1
                app[1]+=1
            elif i=="E":
                dist[1]+=1
                app[2]+=1
            else:
                dist[1]-=1
                app[3]+=1
            temp=min(min(app[0],app[1])+min(app[2],app[3]),k)
            m=max(abs(dist[0])+abs(dist[1])+2*temp,m)
            
        return m