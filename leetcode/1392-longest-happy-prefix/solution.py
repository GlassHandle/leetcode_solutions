class Solution:
    def longestPrefix(self, s: str) -> str:
        MOD=pow(2,47)-1
        l=27
        prefix=[]
        suffix=[]
        hash1=0
        hash2=0
        cr=1
        for i in range(len(s)-1):
            hash1=(hash1*l+ord(s[i])-96)%MOD
            hash2=((ord(s[len(s)-1-i])-96)*cr+hash2)%MOD
            prefix.append(hash1)
            suffix.append(hash2)
            cr=(cr*l)%MOD
        ans=0
        for i in range(len(prefix)):
            if prefix[i]==suffix[i]:
                ans=i+1
        return s[:ans]