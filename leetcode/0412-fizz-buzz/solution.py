class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        b=[]
        for i in range(1,n+1):
            if i%3==0 :
                if i%5==0:
                    b.append("FizzBuzz")
                else:
                    b.append("Fizz")
            elif i%5==0:
                b.append("Buzz")
            else:
                b.append(str(i))
        return b