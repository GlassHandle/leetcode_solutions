from collections import Counter
class Solution:
    def maxDifference(self, s: str) -> int:
        x=Counter(s)
        max_eve=999999
        max_odd=0
        for i in x.values():
            if i%2==0 and i<max_eve:
                max_eve=i
            if i%2==1 and i>max_odd:
                max_odd=i
        return max_odd-max_eve