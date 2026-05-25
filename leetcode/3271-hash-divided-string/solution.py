class Solution:
    def stringHash(self, s: str, k: int) -> str:
        r=""
        for i in range(0,len(s),k):
            o=0
            for j in range(0,k):
                o=o+ord(s[i+j])-97
            r+=(chr(97+o%26))
        return r