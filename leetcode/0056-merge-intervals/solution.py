from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []
        a = intervals[0]
        for b in intervals[1:]:
            if b[0] <= a[1]:
                a[1] = max(a[1], b[1])
            else:
                res.append(a)
                a = b
        res.append(a)
        return res