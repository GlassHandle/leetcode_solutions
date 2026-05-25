class Solution:
    def decodeString(self,s:str)->str:
        ans=[""]
        nums=[]
        i=0
        while i<len(s):
            if s[i].isdigit():
                temp=""
                while s[i].isdigit():
                    temp+=s[i]
                    i+=1
                nums.append(int(temp))
                continue
            elif s[i]=="[":
                ans.append("")
            elif s[i]=="]":
                ans[-2]+=ans[-1]*nums[-1]
                ans.pop()
                nums.pop()
            else:
                ans[-1]+=s[i]
            i+=1
        return"".join(ans)