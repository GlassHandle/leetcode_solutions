class Solution:
    def distinctEchoSubstrings(self, s: str) -> int:
        #me as soon as brute force works :P
        stri=set()
        for i in range(len(s)):
            for j in range(i):
                if s.startswith(s[j:i], i):
                    stri.add(s[j:i])
        return len(stri)