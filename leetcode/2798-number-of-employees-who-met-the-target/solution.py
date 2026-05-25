class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        hours=list(filter(lambda x: x >= target, hours))
        return len(hours)