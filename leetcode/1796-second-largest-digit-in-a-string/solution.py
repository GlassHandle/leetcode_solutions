class Solution:
    def secondHighest(self, s: str) -> int:
        b=[]
        for i in range(0,len(s)):
            if 47<ord(s[i])<58:
                b.append(s[i])
        b=sorted(b)
        print(b)
        if len(b)>0:
            s=b[len(b)-1]
        else:
            return -1
        for i in range(len(b)-1,-1,-1):
            if s!=b[i]:
                return int(b[i])
        return -1