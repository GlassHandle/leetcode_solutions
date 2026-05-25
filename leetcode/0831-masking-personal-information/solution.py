class Solution:
    def maskPII(self, s: str) -> str:
        if '@' in s:
            s=s.lower()
            s=s.split("@")
            return s[0][0]+"*****"+s[0][-1]+'@'+s[1]
        else:
            digits = ''
            for ch in s:
                if '0'<=ch<='9':
                    digits+=ch
            n=digits[-10:]
            code=digits[:-10]
            last="***-***-"+n[-4:]
            if len(code) == 0:
                return last
            else:
                return "+"+"*"*len(code)+"-"+last