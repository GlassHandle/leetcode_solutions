from typing import List

class Solution:
    def compress(self, chars: List[str]) -> int:
        if len(chars) == 1:
            return 1
        
        ans = 0
        n = 1  
        
        for i in range(1, len(chars) + 1):
            if i < len(chars) and chars[i] == chars[i - 1]:
                n += 1  
            else:
                chars[ans] = chars[i - 1]  
                ans += 1
                
                if n > 1:
                    for digit in str(n):  
                        chars[ans] = digit
                        ans += 1
                
                n = 1  
        
        return ans 