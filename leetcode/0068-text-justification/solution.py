class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        ans=[]
        temp=[]
        for i in words:
            if len("".join(temp))+len(i)+len(temp)<=maxWidth:
                temp.append(i)
            else:
                if len(temp) == 1:
                    temp2 = temp[0] + " " * (maxWidth - len(temp[0]))
                else:
                    temp2=""
                    width=(maxWidth-len("".join(temp)))//(len(temp)-1)
                    greater=(maxWidth-len("".join(temp)))%(len(temp)-1)
                    j=0
                    while j < len(temp):
                        temp2 += temp[j]
                        if j < len(temp) - 1:
                            if greater > 0:
                                temp2 += " " * (width + 1)
                                greater -= 1
                            else:
                                temp2 += " " * (width)
                        j += 1
                ans.append(temp2)
                temp=[i]
        temp2 = " ".join(temp)
        temp2 += " " * (maxWidth - len(temp2))
        ans.append(temp2)
        return ans