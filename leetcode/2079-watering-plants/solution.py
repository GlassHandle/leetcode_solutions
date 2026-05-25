class Solution:
    def wateringPlants(self, plants: List[int], capacity: int) -> int:
        ans=0
        ini=capacity
        for i in range(len(plants)):
            if capacity>=plants[i]:
                ans+=1
                capacity-=plants[i]
            else:
                ans+=2*(i)+1
                capacity=ini
                capacity-=plants[i]
        return ans