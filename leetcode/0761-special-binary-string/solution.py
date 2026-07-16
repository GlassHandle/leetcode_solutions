class Solution:
    def makeLargestSpecial(self, s: str) -> str:
        sp=[]
        start=0
        sumi=0
        for i in range(0,len(s)):
            if s[i]=="1":
                sumi+=1
            else:
                sumi-=1
            if sumi==0:
                sp.append("1"+self.makeLargestSpecial(s[start+1:i])+"0")
                start=i+1
        sp.sort(reverse=True)
        return "".join(sp)