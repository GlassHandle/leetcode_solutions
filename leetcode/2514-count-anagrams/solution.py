from math import factorial
from collections import Counter
class Solution:
    def countAnagrams(self, s: str) -> int:
        l=s.split(" ")
        ans=1
        for i in l:
            letter = Counter(i)
            t = factorial(len(i))
            for count in letter.values():
                t //= factorial(count)
            ans*= t
        return ans%1000000007