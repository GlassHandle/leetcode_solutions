class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        k=0
        t=True
        min=len(strs[0])
        for i in strs:
            l=len(i)
            if l<min:
                min=l
        for i in range(0,min):
            for j in range(0,len(strs)-1):
                if strs[j][i] != strs[j+1][i]:
                    t=False
                    break
                else:
                    t=True
            if t==True:
                k+=1
            else:
                break
        return strs[0][0:k]