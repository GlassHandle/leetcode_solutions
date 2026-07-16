# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        a=0
        l=mountainArr.length()-1
        ans=0
        while a<l:
            mid=a+(l-a)//2
            y=mountainArr.get(mid)
            x=mountainArr.get(mid-1)
            z=mountainArr.get(mid+1)
            if x>=y>=z:
                l=mid
            elif x<=y<=z:
                a=mid
            else:
                ans=mid
                break
        a=0
        l=ans
        while a<=l:
            mid=a+(l-a)//2
            y=mountainArr.get(mid)
            if y==target:
                return mid
            if y>target:
                l=mid-1
            else:
                a=mid+1
        a=ans
        l=mountainArr.length()-1
        while a<=l:
            mid=a+(l-a)//2
            y=mountainArr.get(mid)
            if y==target:
                return mid
            if y<target:
                l=mid-1
            else:
                a=mid+1
        return -1