class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        s=[]
        for i in range(0,len(words)):
            for j in range(0,len(words)):
                if j!=i:
                    if words[i] in words[j]:
                        s.append(words[i])
                        break
        return s