class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        for i,j in enumerate(rectangles):
            rectangles[i]=j[0]/j[1]
        rectangles=Counter(rectangles)
        ans=0
        for i in rectangles.values():
            ans+=(i*(i-1))//2
        return ans