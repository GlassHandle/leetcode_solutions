class Solution:
    def countAsterisks(self, s: str) -> int:
        n=s.split('|')
        print(n)
        x=0
        for i in range(0,len(n),2):
            for j in range(0,len(n[i])):
                if n[i][j]=='*':
                    x+=1
        return x