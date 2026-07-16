class Solution:
    def minimumThreshold(self, n: int, edges: List[List[int]], source: int, target: int, k: int) -> int:
        def helper(paths,threshold):
            level=0
            stack=deque([source])
            visited=set()
            while stack and level<=k:
                stack2=deque([])
                while stack:
                    curr=stack.pop()
                    if curr==target:
                        return level
                    visited.add(curr)
                    for i in paths[curr]:
                        if i[0] not in visited:
                            if i[1]<=threshold:
                                stack.append(i[0])
                            else:
                                stack2.append(i[0])
                level+=1
                stack=stack2
            return -1
        a=0
        b=0
        paths=defaultdict(list)
        for i in edges:
            paths[i[0]].append([i[1],i[2]])
            paths[i[1]].append([i[0],i[2]])
            b=max(b,i[2])
        ans=float('inf')
        while a<=b:
            mid=a+(b-a)//2
            temp=helper(paths,mid)
            if temp>=0:
                ans=mid
                b=mid-1
            else:
                a=mid+1
        return ans if ans<10**9+1 else -1