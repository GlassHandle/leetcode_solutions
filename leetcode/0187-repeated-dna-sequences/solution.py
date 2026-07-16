class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        l=set()
        ans=set()
        for i in range(10,len(s)+1):
            b=s[i-10:i]
            if b in l:
                ans.add(b)
            else:
                l.add(b)
            print(b)
        return list(ans)