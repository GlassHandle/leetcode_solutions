class Solution:
    def sortVowels(self, s: str) -> str:
        ans=[]
        x=[]
        y=[]
        for i in s:
            if i in "aeiou":
                x.append(i)
                ans.append("")
            elif i in "AEIOU":
                y.append(i)
                ans.append("")
            else:
                ans.append(i)
        x.sort()
        y.sort()
        x=y+x
        j=0
        for i in range(0,len(ans)):
            if ans[i]=="":
                ans[i]=x[j]
                j+=1
        return "".join(ans)