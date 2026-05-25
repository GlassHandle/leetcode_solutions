class Solution:
    def minWindow(self, s: str, t: str) -> str:
        a=set(t)
        b=Counter(t)
        c=defaultdict(int)
        ans=s
        boolean=False
        window=deque()
        for i in s:
            window.append(i)
            if i in a:
                c[i]+=1
            while window and( window[0] not in a or c[window[0]]>b[window[0]]):
                temp=window.popleft()
                if temp in a:
                    c[temp]-=1
            if all(c[k] >= b[k] for k in b):
                ans="".join(window) if len(window)<len(ans) else ans
                boolean=True
        return ans if boolean else ""