from collections import Counter
class Solution:
    def digitCount(self, num: str) -> bool:
        x=Counter(num)
        print(x)
        for i in range(len(num)):
            if int(num[i])!=x[str(i)]:
                return False
        return True