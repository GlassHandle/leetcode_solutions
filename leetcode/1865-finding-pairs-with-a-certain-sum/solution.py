class FindSumPairs:

    def __init__(self, nums1: List[int], nums2: List[int]):
        self.l1=nums1
        self.l2=nums2
        self.c1=Counter(nums2)
    def add(self, index: int, val: int) -> None:
        old=self.l2[index]
        self.c1[old]-=1
        self.c1[old+val]+=1
        self.l2[index]+=val

    def count(self, tot: int) -> int:
        count=0
        for i in self.l1:
            count+=self.c1[tot-i]
        return count