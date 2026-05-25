class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x:-x[-1])
        ans=0
        total=0
        i=0
        while total<truckSize and i<len(boxTypes):
            if boxTypes[i][0]+total<=truckSize:
                ans+=boxTypes[i][0]*boxTypes[i][1]
                total+=boxTypes[i][0]
            else:
                ans+=boxTypes[i][1]*(truckSize-total)
                break
            i+=1
        return ans