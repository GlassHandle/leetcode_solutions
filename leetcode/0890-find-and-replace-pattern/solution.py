class Solution:
    def findAndReplacePattern(self, words: List[str], pattern: str) -> List[str]:
        ans=[]
        for i in words:
            if len(set(pattern))==len(set(i))==len(set(zip_longest(pattern,i))):
                ans.append(i)
        return ans