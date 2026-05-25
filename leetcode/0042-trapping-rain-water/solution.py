class Solution:
    def trap(self, height: List[int]) -> int:
        net=0
        m=0
        g=max(height)
        c=0
        k=height.count(g)
        for i in height:
            if i>m:
                m=i     
            else:
                net+=(m-i)
            if i==g:
                c+=1
                if c==k:
                    break
        l=len(height)-1
        m1=0
        while height[l]!=m:
            if height[l]>m1:
                m1=height[l]
            else:
                net+=(m1-height[l])
            l-=1
        return net