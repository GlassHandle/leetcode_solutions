class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        if len(flowerbed)==1:
            if n==0 or (n==1 and flowerbed[0]==0):
                return True
            else:
                return False
        for i in range(0,len(flowerbed)):
            if 0<i<len(flowerbed)-1:
                if flowerbed[i]==0 and flowerbed[i-1]==0 and flowerbed[i+1]==0:
                    n-=1
                    flowerbed[i]=1
            elif i==0:
                if flowerbed[0]==0 and flowerbed[1]==0:
                    n-=1
                    flowerbed[0]=1
            else:
                if flowerbed[-2]==0 and flowerbed[-1]==0:
                    n-=1
        return n<=0