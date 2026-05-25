from collections import Counter
class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        freq=Counter(chars)
        ans=0
        for w in words:
            f = Counter(w)
            if all(f[c] <= freq[c] for c in f):
                ans += len(w)
        return ans