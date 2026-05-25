class Solution:
    def toGoatLatin(self, sentence: str) -> str:
        a=sentence.split(" ")
        for i in range(0,len(a)):
            if a[i][0] in "AEIOUaeiou":
                a[i]=a[i]+'ma'+'a'*(i+1)
            else:
                a[i]=a[i][1:]+a[i][0]+'ma'+'a'*(i+1)
        return " ".join(a)