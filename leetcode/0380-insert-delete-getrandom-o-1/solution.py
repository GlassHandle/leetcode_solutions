class RandomizedSet:

    def __init__(self):
        self.hashmap=defaultdict(int)
        self.array=[]
    def insert(self, val: int) -> bool:
        if self.hashmap[val]>0:
            return False
        self.hashmap[val]=len(self.array)+1
        self.array.append(val)
        return True
    def remove(self, val: int) -> bool:
        if self.hashmap[val]:
            ind=self.hashmap[val]-1
            if ind!=len(self.array)-1:
                last=self.array[-1]
                self.array[ind]=last
                self.hashmap[last]=ind+1
            self.hashmap[val]=0
            self.array.pop()
            return True
        return False
    def getRandom(self) -> int:
        index=random.randint(0,len(self.array)-1)
        return self.array[index]

# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()