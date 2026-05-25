class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        version1=version1.split(".")
        version2=version2.split(".")
        while version2 and int(version2[-1])==0:
            version2.pop()
        while version1 and int(version1[-1])==0:
            version1.pop()
        i=0
        for i in range(min(len(version1),len(version2))):
            if int(version1[i])>int(version2[i]):
                return 1
            elif int(version1[i])<int(version2[i]):
                return -1
        if len(version1)>len(version2):
            return 1
        elif len(version2)>len(version1):
            return -1
        else:
            return 0