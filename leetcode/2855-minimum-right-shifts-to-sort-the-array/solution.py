class Solution:
    def minimumRightShifts(self, x):
        n = len(x)
        y, z = 0, -1
        for i in range(n - 1):
            if x[i] > x[i + 1]:
                y += 1
                z = i
        if y > 1:
            return -1
        if y == 0:
            return 0
        if x[-1] > x[0]:
            return -1
        return n - (z + 1)