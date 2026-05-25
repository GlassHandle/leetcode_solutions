class Solution:
    def stringSequence(self, target: str) -> List[str]:
        ans=[]
        for i in range(len(target)):
            temp1=target[0:i]
            for j in 'abcdefghijklmnopqrstuvwxyz':
                if j!=target[i]:
                    ans.append(temp1+j)
                else:
                    break
            ans.append(target[0:i+1])
        return ans