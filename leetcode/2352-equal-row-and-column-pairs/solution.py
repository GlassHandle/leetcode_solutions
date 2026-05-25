from collections import Counter

class Solution:
    def equalPairs(self, grid: List[List[int]]) -> int:
        transposed = list(map(list, zip(*grid)))  
        x = Counter(map(tuple, transposed))  
        y = Counter(map(tuple, grid))  
        
        ans = 0
        for key in y:
            if key in x:
                ans += x[key]*y[key] 
        return ans