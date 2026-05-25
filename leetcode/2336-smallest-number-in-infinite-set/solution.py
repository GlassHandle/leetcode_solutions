class SmallestInfiniteSet:

    def __init__(self):
        self.num=1
        self.s=set()

    def popSmallest(self) -> int:
        if self.s:
            e = min(self.s)
            self.s.remove(e)
            return e
        
        else:
            self.num += 1
            return self.num - 1

    def addBack(self, num: int) -> None:
        if self.num>num:
            self.s.add(num)


# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)