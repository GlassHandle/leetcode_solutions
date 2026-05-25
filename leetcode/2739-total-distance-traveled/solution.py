class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        ans=0
        while mainTank>0 and additionalTank>=0:
            mainTank-=1
            ans+=10
            if ans%50==0 and additionalTank!=0:
                additionalTank-=1
                mainTank+=1
        return ans