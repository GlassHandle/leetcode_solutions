class Solution:
    def add_one(self, s: str) -> str:
        s = list(s)
        i = len(s) - 1
        while i >= 0:
            if s[i] == '0':
                s[i] = '1'
                break
            else:
                s[i] = '0'
                i -= 1
        if i < 0:
            s.insert(0, '1')
        return ''.join(s)
    def numSteps(self, s: str) -> int:
        ans=0
        while s!='1':
            if s[-1]=='0':
                s=s[:-1]
            else:
                s=self.add_one(s)
            ans+=1
        return ans