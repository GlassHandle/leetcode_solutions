class Solution:
    def checkStraightLine(self, coordinates: List[List[int]]) -> bool:
        if len(coordinates)<3:
            return True
        a,b=coordinates[:2]
        dx=a[0]-b[0]
        dy=a[1]-b[1]
        for i in coordinates:
            if dy*(i[0]-a[0])!=dx*(i[1]-a[1]):
                return False
        return True