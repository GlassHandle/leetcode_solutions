class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        def monotonic_stack(arr,abc=0):
            stack=[]
            ans=[]
            for i,j in enumerate(arr):
                while stack and stack[-1][0]>=j:
                    stack.pop()
                if stack:
                    ans.append(stack[-1][1])
                else:
                    ans.append(-1)
                if abc==0:
                    stack.append([j,i])
                else:
                    stack.append([j,len(arr)-1-i])
            return ans
        a=monotonic_stack(heights)
        b=monotonic_stack(heights[::-1],1)[::-1] #this part could be improved by writing monotic stack again but i am not gonna do that 
        ans=0
        # print(a)
        # print(b)
        for i in range(len(heights)):    
            left=a[i]
            if b[i]==-1:
                right=len(heights)
            else:
                right=b[i]
            width=right-left-1
            ans=max(width*heights[i],ans)
        return ans