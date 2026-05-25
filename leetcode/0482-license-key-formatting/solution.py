class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        s=s.replace("-","").upper()
        print(s)
        ans=[]
        ans.append(s[:len(s)%k])
        for i in range(len(s)%k,len(s),k):
            ans.append(s[i:i+k])
        print(ans)
        if len(s)%k:
            return "-".join(ans)
        return "-".join(ans)[1:]