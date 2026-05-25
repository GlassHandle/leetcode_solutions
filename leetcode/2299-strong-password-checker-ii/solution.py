class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password) < 8:
            return False
        l = u = d = s = False 
        sc = set("!@#$%^&*()-+")
        for i, ch in enumerate(password):
            if i > 0 and password[i] == password[i - 1]:
                return False
            if ch.islower():
                l = True
            elif ch.isupper():
                u = True
            elif ch.isdigit():
                d = True
            elif ch in sc:
                s = True
        return l and u and d and s