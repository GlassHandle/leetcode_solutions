class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        @lru_cache(None)
        def help(target):
            if target=="":
                return [""]
            temp=[]
            for i in wordDict:
                if target[:len(i)]==i:
                    a=help(target[len(i):])
                    for j in range(len(a)):
                        if a[j]:
                            temp.append(i+" "+a[j])
                        else:
                            temp.append(i)
            return temp
        return help(s)