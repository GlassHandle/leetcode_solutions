class Solution:
    def minimumLevels(self, possible: List[int]) -> int:
        l=len(possible)
        ones=possible.count(1)
        zeros=l-ones
        bob=ones-zeros
        alice=0
        for i in range(0,l-1):
            if possible[i]==1:
                alice+=1
                bob-=1
            else:
                bob+=1
                alice-=1
            if alice>bob:
                return i+1
        return -1