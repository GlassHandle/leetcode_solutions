class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        m=0
        for i in sentences:
            if i.count(" ")>m:
                m=i.count(" ")
        return m+1