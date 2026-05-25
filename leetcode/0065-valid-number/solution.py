class Solution:
    def isNumber(self,s:str)->bool:
        a=False
        b=False
        c=False
        for i,char in enumerate(s):
            if char.isdigit():
                c=True
            elif char in"+-":
                if i>0 and s[i-1]not in"eE":
                    return False
            elif char in"eE":
                if b or not c:
                    return False
                b=True
                c=False
            elif char==".":
                if a or b:
                    return False
                a=True
            else:
                return False
        return c