class Solution:
    def simplifyPath(self, path: str) -> str:
        path=path.replace("//","/")
        path=path.replace("///","/")
        path=path.split("/")
        net=[]
        for i in path:
            if i==".":
                net=net
            elif i=="":
                net=net
            elif i!='..':
                net.append(i)
            else:
                try:
                    net.pop()
                except:
                    net=[]
        return "/"+"/".join(net)