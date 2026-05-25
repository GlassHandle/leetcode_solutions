class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        count = 0
        for num in range(low, high + 1):
            if 10 <= num < 100:
                if num // 10 == num % 10:
                    count += 1
            elif 1000 <= num < 10000:
                if  num // 1000 + (num // 100) % 10 ==  (num // 10) % 10 + num % 10:
                    count += 1
        return count