class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowel=0
        for i in range(0,len(s)):
            if s[i] in 'aeiouAEIOU':
                if i<len(s)/2:
                    vowel+=1
                else:
                    vowel-=1
        return vowel==0