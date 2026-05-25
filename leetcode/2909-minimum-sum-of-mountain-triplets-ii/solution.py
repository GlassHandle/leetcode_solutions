class Solution:
    def minimumSum(self, arr: List[int]) -> int:
        stack = []
        result = [-1] * len(arr)  
        min_right = arr[-1]
        for i in range(len(arr) - 1, -1, -1):
            result[i] = min_right
            min_right = min(min_right, arr[i])
        m = arr[0]
        ans = 9999999999
        t = False
        for i in range(1, len(arr)-1):
            if result[i] != -1 and result[i] < arr[i] and arr[i] > m:
                ans = min(arr[i] + result[i] + m, ans)
                t = True
            elif arr[i] < m:
                m = arr[i]
        return ans if t else -1