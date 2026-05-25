class Solution:
    def findCenter(self, edge: List[List[int]]) -> int:
        return list(set(edge[0])&set(edge[1]))[0]