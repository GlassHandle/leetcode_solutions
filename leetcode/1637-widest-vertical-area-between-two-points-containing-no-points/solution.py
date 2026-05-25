class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        x = []
        for p in points:
            x.append(p[0])
        x.sort()
        prev = x[0]
        gap = 0
        for val in x:
            if val - prev > gap:
                gap = val - prev
            prev = val
        return gap