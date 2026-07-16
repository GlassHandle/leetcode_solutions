class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        def calc(curr,nums):
            temp=0
            l=26
            for i in range(0,curr):
                j=ord(nums[i])-97
                temp=(j+temp*l)%mod
            hashes=[]
            if temp==hashhh:
                hashes.append(0)
            p=pow(l,curr-1,mod)
            for i in range(curr,len(nums)):
                temp=temp-(ord(nums[i-curr])-97)*(p)
                temp*=l
                temp=(temp+(ord(nums[i])-97))%mod
                if temp==hashhh:
                    hashes.append(i-curr+1)
            return hashes
        def gethashhh(stri):
            temp=0
            l=26
            for i in stri:
                temp=(ord(i)-97+temp*l)%mod
            return temp
        if len(s)<len(a):
            return []
        elif len(s)<len(b):
            return []
        mod=pow(2,32)-1
        hashhh=gethashhh(a)
        hashesa=calc(len(a),s)
        hashhh=gethashhh(b)
        hashesb=calc(len(b),s)
        an=0
        bn=0
        ans=[]
        while an<len(hashesa) and bn<len(hashesb):
            if abs(hashesb[bn]-hashesa[an])<=k:
                ans.append(hashesa[an])
                an+=1
            elif hashesb[bn]<hashesa[an]:
                bn+=1
            else:
                an+=1
        return ans