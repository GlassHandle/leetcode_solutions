class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        d={} 
        a=0
        for i in key:
            if i!=' ' and i not in d:
                d[i]=chr(97+a)
                a+=1
        d[" "]=" "
        ans=""
        for i in message:
            ans+=d[i]
        return ans