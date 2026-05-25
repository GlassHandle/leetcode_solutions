class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def generate(n,s,cc,co,l):
            if len(s)==2*n:
                l.append(s)
                return
            else:
                if co==n:
                    generate(n,s+")",cc+1,co,l)
                elif co==cc:
                    generate(n,s+"(",cc,co+1,l)
                else:
                    generate(n,s+"(",cc,co+1,l)
                    generate(n,s+")",cc+1,co,l)
        l=[]
        generate(n,"",0,0,l)
        return l