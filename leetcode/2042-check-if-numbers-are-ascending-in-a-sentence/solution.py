class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        tokens = s.split()
        prev_number = -1 
        for token in tokens:
            if token.isdigit():
                current_number = int(token)
                if current_number <= prev_number:
                    return False
                prev_number = current_number
        return True