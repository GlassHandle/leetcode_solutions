class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        summ = 0
        skill.sort()
        target = skill[0] + skill[-1]
        left = 0
        right = len(skill) - 1
        while left <= right:
            if skill[left] + skill[right] != target:
                return -1
            if skill[left] + skill[right] == target:
                summ += skill[left] * skill[right]
                left += 1
                right -= 1
        return summ