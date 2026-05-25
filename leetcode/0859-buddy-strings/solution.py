class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s)==len(goal):
            if s==goal and len(set(s))!=len(s):
                return True
            a=0
            b=0
            c=0
            d=0
            for i in range(0,len(s)):
                if s[i]!=goal[i]:
                    if a==0:
                        a=s[i]
                        b=goal[i]
                    elif c==0:
                        c=s[i]
                        d=goal[i]
                    else:
                        return False
            return a==d and b==c if a!=0 else False
        return False