from typing import List

class Solution:
    def cre(self, g: List[int], n: int, l: List[str]):
        if len(g) == n:
            l.append("".join(map(str, g)))
            return
        if not g: 
            self.cre([1], n, l)
            self.cre([0], n, l)
        elif g[-1] == 0:
            self.cre(g + [1], n, l)  
        else:
            self.cre(g + [1], n, l)
            self.cre(g + [0], n, l)

    def validStrings(self, n: int) -> List[str]:
        l = []
        self.cre([], n, l)
        return l