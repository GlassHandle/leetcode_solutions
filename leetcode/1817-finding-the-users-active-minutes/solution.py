class Solution:
    def findingUsersActiveMinutes(self, logs: List[List[int]], k: int) -> List[int]:
        ans=[0]*(k+1)
        x=defaultdict(set)
        for i in logs:
            x[i[0]].add(i[1])
        for i in x.keys():
            ans[len(x[i])]+=1
        return ans[1:]