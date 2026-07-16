class Solution:
    def numDecodings(self, s: str) -> int:
        @lru_cache(None)
        def count(s):
            if len(s)==1 and s!="0":
                return 1
            if s and int(s[0])==0:
                return 0
            elif len(s)==2 and int(s)<=26:
                if s[1]=="0":
                    return 1
                return 2
            else:
                if int(s[:2])>26:
                    return count(s[1:])
                else:
                    return count(s[2:])+count(s[1:])
        return count(s)