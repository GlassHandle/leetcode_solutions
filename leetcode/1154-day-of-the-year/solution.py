class Solution:
    def dayOfYear(self, date: str) -> int:
        arr=[31,28,31,30,31,30,31,31,30,31,30,31]
        day=int(date[-2:])
        month=int(date[-5:-3])
        year=int(date[0:4])
        for i in range(0,month-1):
            day+=arr[i]
        if year%4==0 and month>2:
            if year%100==0:
                if year%400==0:
                    return day+1
                return day
            return day+1
        return day