class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        stack=[0]
        visited=[0]*len(rooms)
        visited[0]=1
        while stack:
            stack2=[]
            for i in stack:
                for j in rooms[i]:
                    if visited[j]==0:
                        stack2.append(j)
                        visited[j]=1
            stack=stack2
        return all(visited)==1