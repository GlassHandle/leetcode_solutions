class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
        ans=0
        x=0
        for i in bank:
            n=i.count("1")
            if "1" in i:
                ans+=x*n
                x=n
        return ans