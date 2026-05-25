class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        count=0
        i=0
        while i<len(s) and count!=k:
            if s[i]=='1':
                count+=1
            i+=1
        if i==len(s) and count!=k:
            return ""
        ans=s[:i]
        window=deque(list(ans))
        while window[0]!='1':
            window.popleft()
        ans="".join(window)
        window=deque(list(ans))
        for j in range(i,len(s)):
            if s[j]=='1':
                window.append(s[j])
                while window[0]!='1':
                    window.popleft()
                window.popleft()
                while window[0]!='1':
                    window.popleft()
                if len(window)<len(ans):
                    ans="".join(window)
                elif len(window)==len(ans):
                    ans=min("".join(window),ans)
            else:
                window.append(s[j])
        return ans