class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        for i in range(0,len(prices)):
            b=1
            try:
                while True:
                    if prices[i]>=prices[i+b]:
                        break
                    b+=1
                prices[i]-=prices[i+b]
            except:
                prices[i]=prices[i]
            b=1
        return prices