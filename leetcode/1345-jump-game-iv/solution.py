class Solution:
    def minJumps(self, arr: List[int]) -> int:
        vals = defaultdict(list)
        visited = [False] * len(arr)
        queue=deque([0])
        for idx, val in enumerate(arr):
            vals[val].append(idx)
        level=0
        while queue:
                for i in range(len(queue)):
                    top=queue.popleft()
                    visited[top]=True
                    if top==len(arr)-1:
                        return level
                    if top>0 and not visited[top-1]:
                        visited[top-1]=True
                        queue.append(top-1)
                    if top<len(arr)-1 and not visited[top+1]:
                        visited[top+1]=True
                        queue.append(top+1)
                    for i in vals[arr[top]]:
                        if not visited[i]:
                            visited[i]=True
                            queue.append(i)
                    vals[arr[top]].clear()
                level+=1
        return False