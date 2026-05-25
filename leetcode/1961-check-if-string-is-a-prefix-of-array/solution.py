class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        for i in range(1,len(words)+1):
            if "".join(words[0:i])==s:
                return True
            if len("".join(words[0:i]))>len(s):
                break
        return False
        