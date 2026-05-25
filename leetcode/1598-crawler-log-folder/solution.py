class Solution:
    def minOperations(self, logs: List[str]) -> int:
        a=0
        for i in logs:
            if i=="../":
                a-=1 if a>0 else 0
            elif i!="./":
                a+=1
        return a