from typing import List
import bisect

class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        ans = []
        n = len(potions)
        
        for spell in spells:
            left, right = 0, n - 1
            while left <= right:
                mid = left + (right - left) // 2
                if potions[mid] * spell >= success:
                    right = mid - 1  
                else:
                    left = mid + 1 
            ans.append(n - left)  
            
        return ans
