class Solution:
    def secondsToRemoveOccurrences(self, s: str) -> int:
        ans=0
        while 1:
            x=s.replace("01","10")
            if s!=x:
                ans+=1
                s=x
            else:
                break 
        return ans