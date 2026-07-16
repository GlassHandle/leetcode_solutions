class Solution:
    def longestDecomposition(self, text: str) -> int:
        a=0
        b=len(text)-1
        prev1=0
        ans=0
        n=len(text)
        resolved_text=0
        while a<b:
            print(a,b)
            if text[a]!=text[b]:
                a+=1
                continue
            else:
                if (text[prev1:a+1]==text[n-a-1:b+1]):
                    resolved_text+=len(text[prev1:a+1])*2
                    b=n-a-2
                    prev1=a+1
                    a+=1
                    ans+=1
                else:
                    a+=1
        if resolved_text==len(text):
            return 2*ans
        else:
            return 2*ans+1
        