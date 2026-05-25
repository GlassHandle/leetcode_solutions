class Solution:
    def processStr(self, s: str) -> str:
        st=""
        for i in s:
            if i=="*":
                if st:
                    st=st[:-1]
            elif i=="%":
                st=st[::-1]
            elif i=="#":
                st+=st
            else:
                st+=i
        return st