class Solution:
    def sortSentence(self, s: str) -> str:
        ans=[""]*10
        s=s.split(" ")
        for i in s:
            ans[int(i[-1])]=i[:-1]+" "
        return "".join(ans)[:-1]