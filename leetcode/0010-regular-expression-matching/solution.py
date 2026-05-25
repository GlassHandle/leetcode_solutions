class Solution:
    def check(self,s,p,l,i,j,memo):
        if (i,j) in memo:
            return
        if i==len(s) and j==len(p):
            l.append(True)
            memo[(i,j)]=True
            return
        if j==len(p):
            memo[(i,j)]=False
            return
        if i<len(s) and (p[j]==s[i] or p[j]=="."):
            self.check(s,p,l,i+1,j+1,memo)
            if l:
                memo[(i,j)]=True
                return
        if j+1<len(p) and p[j+1]=="*":
            self.check(s,p,l,i,j+2,memo)
            if l:
                memo[(i,j)]=True
                return
            if i<len(s) and (p[j]==s[i] or p[j]=="."):
                self.check(s,p,l,i+1,j,memo)
                if l:
                    memo[(i,j)]=True
                    return
        memo[(i,j)]=False
        return

    def isMatch(self,s:str,p:str)->bool:
        l=[]
        memo={}
        self.check(s,p,l,0,0,memo)
        return bool(l)
