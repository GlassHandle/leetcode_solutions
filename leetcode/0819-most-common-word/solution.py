import re
import collections 
class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        paragraph = re.sub(r"[!?',;.\s]+", " ", paragraph).lower().strip()
        paragraph = paragraph.split()
        x=collections.Counter(paragraph)
        max=0
        r=0
        for i in x.keys():
            if x[i]>max:
                if i not in banned:
                    max=x[i]
                    r=i
        return r