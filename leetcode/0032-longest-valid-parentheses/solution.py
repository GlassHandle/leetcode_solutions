class Solution:
    def longestValidParentheses(self, s: str) -> int:
        if len(list(set(s)))==1:
            return 0
        max=0
        for i in range(0,len(s)):
            n=s[i:]
            l=[]
            k=0
            for j in n:
                if j =="(":
                    l.append("(")
                    k+=1
                else:
                    try:
                        if l[-1]=="(":
                            l.pop()
                            k+=1
                        else:
                            break
                    except:
                        break
                if not l and k>max:
                    max=k
        return max