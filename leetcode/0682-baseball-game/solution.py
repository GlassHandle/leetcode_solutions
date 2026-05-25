class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ans=[]
        for i in operations:
            if i not in "CD+":
                ans.append(int(i))
                
            elif i=="C":
                a=ans.pop()
            elif i=="D":
                ans.append(2*int(ans[-1]))
            else:
                ans.append(int(ans[-1])+int(ans[-2]))
        return sum(ans)