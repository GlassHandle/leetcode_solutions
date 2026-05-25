class RecentCounter:

    def __init__(self):
        self.dec=[]

    def ping(self, t: int) -> int:
        while self.dec and self.dec[0]<t-3000:
            self.dec.pop(0)
        self.dec.append(t)
        return len(self.dec)


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)