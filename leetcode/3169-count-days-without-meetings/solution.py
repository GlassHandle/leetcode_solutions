class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        meetings.sort()  
        occupied_days = 0
        prev_end = 0

        for start, end in meetings:
            if start > prev_end + 1:
                occupied_days += end - start + 1
            else:
                occupied_days += max(0, end - prev_end)
            prev_end = max(prev_end, end)
        
        return days - occupied_days
