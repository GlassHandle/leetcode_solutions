class Solution:
    def closestTarget(self, words: List[str], target: str, startIndex: int) -> int:
        l=startIndex
        r=(startIndex+1)%len(words)
        ans=0
        while words[l]!=target and words[r]!=target:
            if r==startIndex:
                return -1
            if l>0:
                l-=1
            else:
                l=len(words)-1
            if r<len(words)-1:
                r+=1
            else:
                r=0
            ans+=1
        if words[r]==target and words[l]!=target:
            return ans+1
        return ans