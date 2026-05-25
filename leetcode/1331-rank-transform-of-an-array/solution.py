from collections import Counter
class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        num=Counter(sorted(arr))
        x=1
        for i in num.keys():
            num[i]=x
            x+=1
        ans=[]
        for i in arr:
            ans.append(num[i])
        return ans