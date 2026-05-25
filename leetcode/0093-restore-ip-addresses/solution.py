class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        def helper(i,curr):
            if curr and (curr[-1].startswith('0') and len(curr[-1]) > 1):
                return
            if i==len(s) and len(curr)==4 and int(curr[-1])<=255:
                ans.add(".".join(curr))
                return
            if len(curr)>4 or i==len(s) or (curr and int(curr[-1])>255):
                return
            temp=curr[:-1]+[(curr[-1] if curr else "")+s[i]]
            helper(i+1,temp)
            temp2=curr[:]
            temp2.append(s[i])
            helper(i+1,temp2)
        ans=set()
        helper(0,[])
        return list(ans)