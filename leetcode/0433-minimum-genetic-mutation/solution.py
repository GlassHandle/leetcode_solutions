class Solution:
    def minMutation(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return -1
        wordList.append(beginWord)
        wordSet=set(wordList)
        stack=[beginWord]
        visited=set()
        ans=1
        while stack:
            stack2=[]
            for i in stack:
                    for j in range(len(i)):
                        for k in "AGTC":
                            parse=i[0:j]+k+i[j+1:]
                            if parse in wordSet and parse not in visited:
                                if parse==endWord:
                                    return ans
                                stack2.append(parse)
                                visited.add(parse)
            ans+=1
            stack=stack2 
            print(stack)  
        return -1