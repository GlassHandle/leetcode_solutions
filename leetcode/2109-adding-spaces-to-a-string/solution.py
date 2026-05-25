class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        ans=""
        spaces=[0]+spaces
        for i in range(1,len(spaces)):
            ans+=s[spaces[i-1]:spaces[i]]+" "
        ans+=s[spaces[-1]:]
        return ans