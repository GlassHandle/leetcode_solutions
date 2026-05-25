class Solution:
    def twoOutOfThree(self, list1: List[int], list2: List[int], list3: List[int]) -> List[int]:
        return list(set(list1) & set(list2) | set(list3) & set(list2) | set(list1) & set(list3))