class Solution:
    def maxScoreWords(self, words: List[str], letters: List[str], score: List[int]) -> int:
        letter_map=Counter(letters)
        @lru_cache(None)
        def helper(curr,ma):
            if curr==len(words):
                return 0
            temp1=helper(curr+1,ma)
            mal=list(ma)
            ans=0
            t=True
            for i in words[curr]:
                mal[ord(i) - 97] += 1
                ans += score[ord(i) - 97]
                if mal[ord(i) - 97] > letter_map[i]:
                    t = False
                    break
            if not t:
                return temp1
            return max(temp1,helper(curr+1,tuple(mal))+ans)
        ma=tuple([0]*26)
        return helper(0,ma)