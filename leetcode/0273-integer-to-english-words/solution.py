class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"
        a = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
        b = ["", "Ten", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
        teens = ["Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
        c = ["", "Thousand", "Million", "Billion"]
        def three_digits(n):
            result = ""
            if n >= 100:
                result += a[n // 100] + " Hundred "
                n %= 100
            if 10 < n < 20:
                result += teens[n - 11] + " "
            else:
                if n >= 10:
                    result += b[n // 10] + " "
                if n % 10:
                    result += a[n % 10] + " "
            return result.strip()
        
        
        groups = []
        while num > 0:
            groups.append(num % 1000)
            num //= 1000
        result = ""
        for i in range(len(groups)):
            if groups[i] != 0:
                result = three_digits(groups[i]) + " " + c[i] + " " + result
        
        return result.strip()
