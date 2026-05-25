class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        def product_of_digits(x):
            product = 1
            for digit in str(x):
                product *= int(digit)
            return product
        while True:
            prod = product_of_digits(n)
            if prod % t == 0:
                return n
            n += 1