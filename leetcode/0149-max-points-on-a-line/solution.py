class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        if len(points)<3:
            return len(points)
        ans=0
        for i in range(0,len(points)):
            net=defaultdict(int)
            if_dem_zero=0
            for j in range(i+1,len(points)):
                if (points[j][0]==points[i][0]):
                    if_dem_zero+=1
                else:
                    temp=(points[j][1]-points[i][1])/(points[j][0]-points[i][0])
                    net[temp]+=1
            for i in net.keys(): 
                ans=max(ans,net[i]+1)
            ans=max(ans,if_dem_zero+1)
        return ans