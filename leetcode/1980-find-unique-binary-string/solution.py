class Solution:
    def uni(self,n:List[str],i:int,nums,g):
        if i==len(nums):
            g.append(n)
            return
        self.uni(n,i+1,nums,g)
        k=n[:]
        k[i]="0"
        self.uni(k,i+1,nums,g)
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        l=["1"]*len(nums)
        g=[]
        self.uni(l,0,nums,g)
        for i in g:
            if "".join(i) not in nums:
                return "".join(i)