class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        ans=[]
        for i in asteroids:
            if i<0:
                while len(ans)>0 and ans[-1]>0 and -i>ans[-1] :
                    ans.pop()
                if ans and -i==ans[-1]:
                    ans.pop()
                    pass
                elif not ans or ans[-1]<0:
                    ans.append(i)
            else:
                ans.append(i)
        return ans