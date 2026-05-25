from typing import List

class Solution:
    def oddString(self, words: List[str]) -> str:
        def g(w):
            return tuple(ord(w[i + 1]) - ord(w[i]) for i in range(len(w) - 1))

        d ={}
        for w in words:
            diff= g(w)
            if diff in d:
                d[diff].append(w)
            else:
                d[diff]=[w]
        for diff, word_list in d.items():
            if len(word_list) == 1:
                return word_list[0] 