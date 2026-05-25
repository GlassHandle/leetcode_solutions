class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        def lem(s,l,k):
            if l==-1:
                k.append(s)
                return 
            if 97<=ord(s[l]):
                n=list(s)
                n[l]=chr(ord(n[l])-32)
                n="".join(n)
                lem(n,l-1,k)
                lem(s,l-1,k)
            elif 65<=ord(s[l])<=90:
                n=list(s)
                n[l]=chr(ord(n[l])+32)
                n="".join(n)
                lem(n,l-1,k)
                lem(s,l-1,k)
            else:
                lem(s,l-1,k)
        k=[]
        lem(s,len(s)-1,k)
        return k