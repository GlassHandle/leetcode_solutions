class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        ans=[]
        curr=customers[0][0]
        for i in customers:
            if curr<i[0]:
                ans.append(i[1])
                curr=i[0]+i[1]
            else:
                ans.append(curr-i[0]+i[1])
                curr+=i[1]
        return sum(ans)/len(ans)