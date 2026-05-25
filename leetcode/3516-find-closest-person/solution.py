class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        if abs(z-y)==abs(x-z):
            return 0
        elif abs(z-y)<abs(x-z):
            return 2
        else:
            return 1