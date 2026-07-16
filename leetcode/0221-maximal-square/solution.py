class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        def larg_box(heights):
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
            b=monotonic_stack(heights[::-1],1)[::-1]
            ans=0
            print(a)
            print(b)
            for i in range(len(heights)):    
                left=a[i]
                if b[i]==-1:
                    right=len(heights)
                else:
                    right=b[i]
                width=right-left-1
                ans=max(min(width,heights[i])**2,ans)
            return ans
        heights=[0]*len(matrix[0])
        ans=0
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j]=="0":
                    heights[j]=0
                else:
                    heights[j]+=1
            ans=max(ans,larg_box(heights))
        return ans