class Solution:
    def calculateScore(self, instructions: List[str], values: List[int]) -> int:
        completed=set()
        j=0
        ans=0
        while 0<=j<len(values):
            if j in completed:
                break
            completed.add(j)
            if instructions[j]=='add':
                ans+=values[j]
                j+=1
            else:
                j+=values[j]
        return ans
                
