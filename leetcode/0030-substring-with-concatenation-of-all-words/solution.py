class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        a=Counter(words)
        c=len(words[0])
        n=len(words)
        ans=[]
        for k in range(c):
            b=Counter()
            j=k
            for i in range(n):
                if k+i*c+c>len(s):
                    break
                word=s[k+i*c:k+(i+1)*c]
                b[word]+=1
            if b==a:
                ans.append(j)
            for i in range(k+n*c,len(s)+1,c):
                out_word=s[i-n*c:i-n*c+c]
                in_word=s[i:i+c]
                b[out_word]-=1
                if b[out_word]==0:
                    del b[out_word]
                if i+c<=len(s):
                    b[in_word]+=1
                j+=c
                if b==a:
                    ans.append(j)
        return ans