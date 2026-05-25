class Solution:
    def maxSumDivThree(self, nums: List[int]) -> int:
        num = sum(nums)
        if num % 3 == 0:
            return num
        rem1 = []
        rem2 = []
        for n in nums:
            if n % 3 == 1:
                rem1.append(n)
            elif n % 3 == 2:
                rem2.append(n)
        rem1.sort()
        rem2.sort()
        if num % 3 == 1:
            option1 = num - rem1[0] if rem1 else float('-inf')
            option2 = num - sum(rem2[:2]) if len(rem2) > 1 else float('-inf')
            return max(option1, option2)
        if num % 3 == 2:
            option1 = num - rem2[0] if rem2 else float('-inf')
            option2 = num - sum(rem1[:2]) if len(rem1) > 1 else float('-inf')
            return max(option1, option2)