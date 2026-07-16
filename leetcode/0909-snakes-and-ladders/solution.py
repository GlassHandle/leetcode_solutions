class Solution:
    def snakesAndLadders(self, board: List[List[int]]) -> int:
        def flatten(arr):
            ans=[]
            l=0
            for i in range(len(arr)-1,-1,-1):
                for j in range(len(arr[0])):
                    if l==0:
                        ans.append(arr[i][j])
                    else:
                        ans.append(arr[i][len(arr[0])-1-j])
                l^=1
            return ans
        board2=flatten(board)
        stack=[1]
        visited=set()
        ans=0
        while stack:
            stack2=[]
            for i in stack:
                    for j in range(1,7):
                        for j in range(1, 7):
                            nxt=i+j
                            if nxt>len(board2):
                                continue
                            if board2[nxt-1]!=-1:
                                nxt=board2[nxt - 1]
                            if nxt==len(board2):
                                return ans+1
                            if nxt not in visited:
                                visited.add(nxt)
                                stack2.append(nxt)   
            ans+=1
            stack=stack2   
        return -1