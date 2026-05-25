class Solution:
    def shiftingLetters(self, s: str, shifts: List[int]) -> str:
        s=list(s)
        s.reverse()
        curr=0
        j=0
        for i in reversed(shifts):
            curr+=i
            s[j]=chr((ord(s[j])-97+curr)%26+97)
            j+=1
        return "".join(reversed(s))