class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i):
            if i>=len(questions):
                return 0
            a,b=questions[i]
            return max(helper(i+b+1)+a,helper(i+1))
        return helper(0)