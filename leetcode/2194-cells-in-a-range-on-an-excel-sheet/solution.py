class Solution:
    def cellsInRange(self, s: str) -> List[str]:
        s1=s[0]
        s2=int(s[1])
        s3=s[3]
        s4=int(s[4])
        ans=[]
        j=0
        while chr(ord(s1)+j)!=chr(ord(s3)+1):
            for i in range(s2,s4+1):
                ans.append(chr(ord(s1)+j)+str(i))
            j+=1
        return ans
        