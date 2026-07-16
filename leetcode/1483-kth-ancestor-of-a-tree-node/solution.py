class TreeAncestor:

    def __init__(self, n: int, parent: List[int]):
        self.l=n.bit_length()
        self.dp=[[-1 for _ in range(self.l)] for _ in range(n)]
        for i in range(n):
            self.dp[i][0]=parent[i]
        for i in range(1,self.l):
            for j in range(1,n):
                if self.dp[j][i-1]!=-1:
                    self.dp[j][i]=self.dp[self.dp[j][i-1]][i-1]
                else:
                    self.dp[j][i] = -1
    def getKthAncestor(self, node: int, k: int) -> int:
        for j in range(self.l):
            if node == -1:
                return -1
            if k&(1<<j):
                node=self.dp[node][j]
        return node


# Your TreeAncestor object will be instantiated and called as such:
# obj = TreeAncestor(n, parent)
# param_1 = obj.getKthAncestor(node,k)