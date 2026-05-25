class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        ans=[]
        for i in range(len(names)):
            ans.append([heights[i],names[i]])
        ans.sort(reverse=True)
        return [height for i,height in ans]