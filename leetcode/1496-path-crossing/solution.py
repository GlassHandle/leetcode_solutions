class Solution:
    def isPathCrossing(self, path: str) -> bool:
        right=0
        up=0
        l=set()
        l.add((0,0))
        for i in path:
            if i=="N":
                up+=1
            elif i=="S":
                up-=1
            elif i=="E":
                right+=1
            else:
                right-=1
            a=len(l)
            l.add((right,up))
            if len(l)==a:
                return True
        return False