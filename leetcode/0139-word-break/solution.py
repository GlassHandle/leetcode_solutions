class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        @lru_cache(None)
        def help(target):
            if target=="":
                return True
            for i in wordDict:
                if target[:len(i)]==i:
                    if help(target[len(i):]):
                        return True
            return False
        return help(s)