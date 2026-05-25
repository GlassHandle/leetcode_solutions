class Solution:
    def removeSubfolders(self, folder: List[str]) -> List[str]:
        folder.sort()
        temp=folder[0].split("/")
        ans=["/".join(temp)]
        for i in folder:
            i=i.split("/")
            if i[:len(temp)]==temp:
                pass
            else:
                temp=i
                ans.append("/".join(i))
        return ans