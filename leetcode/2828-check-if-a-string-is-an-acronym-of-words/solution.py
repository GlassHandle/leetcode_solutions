class Solution:
    def isAcronym(self, words: List[str], s: str) -> bool:
        if len(s)!=len(words):
            return False
        ans=""
        for i in words:
            ans+=i[0]
        return ans==s