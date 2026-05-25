class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        a=0
        b=len(people)-1
        ans=0
        people.sort()
        while a<=b:
            if people[a]+people[b]<=limit:
                a+=1
            ans+=1
            b-=1
        return ans