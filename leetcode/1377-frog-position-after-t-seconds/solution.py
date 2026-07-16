class Solution:
    def frogPosition(self, n: int, edges: List[List[int]], t: int, target: int) -> float:
        def helper():
            a=defaultdict(list)
            for i in edges:
                a[i[0]].append(i[1])
                a[i[1]].append(i[0])
            return a
        visited=set()
        all_childs=helper()
        stack=[[1,1]]
        time=0
        depth=0
        while stack and depth<t:
            stack2=[]
            for i in stack:
                temp=False
                visited.add(i[0])
                for j in all_childs[i[0]]:
                    if j not in visited:
                        temp=True
                        if depth==0:
                            stack2.append((j,(i[1])/(len(all_childs[i[0]]))))
                        else:    
                            stack2.append((j,(i[1])/(len(all_childs[i[0]])-1)))
                if not temp:
                    stack2.append(i)
            stack=stack2
            depth+=1
        for i in stack:
            if i[0]==target:
                return i[1]
        return 0