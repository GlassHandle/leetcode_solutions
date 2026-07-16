class Solution:
    def countWordOccurrences(self, chunks: list[str], queries: list[str]) -> list[int]:
        s="".join(chunks)
        final_s=[]
        s=s.replace("--"," ")
        s=s.split(" ")
        for i in range(len(s)):
            final_s.append(s[i].strip("-"))
        final=Counter(final_s)
        ans=[]
        for i in queries:
            ans.append(final[i])
        return ans