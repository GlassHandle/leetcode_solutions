from typing import List

class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        ans = []
        supplies = set(supplies)
        can_make = set()

        for _ in range(len(recipes)):
            changed = False
            for i in range(len(recipes)):
                if recipes[i] not in can_make and set(ingredients[i]) <= supplies:
                    supplies.add(recipes[i])
                    can_make.add(recipes[i])
                    changed = True 

            if not changed: 
                break

        for i in range(len(recipes)):
            if set(ingredients[i]) <= supplies:
                ans.append(recipes[i])
        return ans
