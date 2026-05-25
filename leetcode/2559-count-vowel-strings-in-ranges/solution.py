class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        l=[0]
        t=0
        for i in words:
            if i[0] in 'aeiou' and i[-1] in 'aeiou':
                t+=1
                l.append(t)
            else:
                l.append(t)
        l.append(t)
        t=[]
        print(l)
        for i in queries:
            t.append(l[i[1]+1]-l[i[0]])
        return t