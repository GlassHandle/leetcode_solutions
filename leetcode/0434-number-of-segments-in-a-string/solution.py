class Solution:
    def countSegments(self, s: str) -> int:
        s=s.split()
        print(s)
        try:
            s=s.filter("")
        finally:
            print(s)
            try:
                return len(s)
            except:
                return 0