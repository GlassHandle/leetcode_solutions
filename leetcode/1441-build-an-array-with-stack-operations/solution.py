class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        a=1
        ans=[]
        i=0
        while i<len(target):
            if a==target[i]:
                ans.append("Push")
                i+=1
            else:
                ans.append("Push")
                ans.append("Pop")
            a+=1
        return ans