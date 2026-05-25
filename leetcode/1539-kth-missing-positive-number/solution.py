class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        skipped=0
        curr=1
        i=0
        while i<len(arr):
            if arr[i]==curr:
                i+=1
            else:
                skipped+=1
                if skipped==k:
                    return curr
            curr+=1
        return arr[-1]+k-skipped