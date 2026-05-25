class Solution:
    def hammingDistance(self, start: int, goal: int) -> int:
        start=bin(start)[2:]
        goal=bin(goal)[2:]
        ans=0
        if len(start)<len(goal):
            start="0"*(len(goal)-len(start))+start
        else:
            goal="0"*abs(len(goal)-len(start))+goal
        for i in range(0,len(start)):
            if goal[i]!=start[i]:
                ans+=1
        return ans