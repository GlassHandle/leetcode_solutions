class Solution:
    def pathInZigZagTree(self, label: int) -> List[int]:
        ans=[label]
        while ans[-1]>1:
            temp1 = 2**math.floor(math.log(max(1,ans[-1]//2),2))
            temp2=temp1*2-ans[-1]//2
            print(temp1,temp2)
            ans.append(temp2-1+temp1)
        return ans[::-1]