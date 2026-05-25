class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulk=True if length>=10000 or height>=10000 or width>=10000 or length*height*width>=1000000000 else False
        heav=True if mass>=100 else False
        return "Both" if bulk and heav else "Bulky" if bulk else "Heavy" if heav else "Neither"