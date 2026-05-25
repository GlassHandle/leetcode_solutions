from itertools import permutations
class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        l=sorted(permutations("123456789"[0:n]))
        return "".join(l[k-1])