class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        a=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        l=[""]*len(words)
        for i in range(0,len(words)):
            for j in range(0,len(words[i])):
                l[i]+=a[ord(words[i][j])-97]
        return len(list(set(l)))