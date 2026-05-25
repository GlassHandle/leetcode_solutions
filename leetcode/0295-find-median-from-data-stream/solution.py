class MedianFinder:

    def __init__(self):
        self.nums=[]
        self.l=0

    def addNum(self, num: int) -> None:
        self.l += 1
        if self.l == 1:
            self.nums.append(num)
        else:
            for i in range(self.l - 1):
                if self.nums[i] > num:
                    self.nums.insert(i, num)
                    return
            self.nums.append(num) 
    def findMedian(self) -> float:
        k=0
        n= len(self.nums)
        if n%2==0:
             return (self.nums[n // 2 - 1] + self.nums[n // 2]) / 2
        else:
            return int(self.nums[n//2])

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()