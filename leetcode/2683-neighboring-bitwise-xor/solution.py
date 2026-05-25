class Solution:
    def doesValidArrayExist(self, derived: List[int]) -> bool:
        a=0
        for i in range(0,len(derived)):
            a^=derived[i]
        return a==0