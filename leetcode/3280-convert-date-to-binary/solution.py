class Solution(object):
    def convertDateToBinary(self, date):
        l=date.split("-")
        for i in range(0,len(l)):
            l[i]=bin(int(l[i])).replace("0b","")
        return "-".join(l)