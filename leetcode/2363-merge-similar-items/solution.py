class Solution:
    def mergeSimilarItems(self, items1: List[List[int]], items2: List[List[int]]) -> List[List[int]]:
        d = {}
        for a in items1:
            val = a[0]
            wt = a[1]
            if val in d:
                d[val] += wt
            else:
                d[val] = wt
        for b in items2:
            val = b[0]
            wt = b[1]
            if val in d:
                d[val] += wt
            else:
                d[val] = wt
        res = []
        for c in d:
            res.append([c, d[c]])
        res.sort() 
        return res