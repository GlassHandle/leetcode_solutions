class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        def dfs(curr,temp):
            if curr==beginWord:
                ans.append((temp+[curr])[::-1])
                return
            for i in all_bfs[curr]:
                dfs(i,temp+[curr])
            return
        if endWord not in wordList:
            return []
        wordList.append(beginWord)
        wordSet=set(wordList)
        stack=[beginWord]
        visited={beginWord}
        found=0
        all_bfs=defaultdict(list)
        while stack:
            stack2=set()
            levelVisited=set()
            for i in stack:
                    for j in range(len(i)):
                        for k in "abcdefghijklmnopqrstuvwxyz":
                            parse=i[0:j]+k+i[j+1:]
                            if parse!=i and parse in wordSet and parse not in visited:
                                if parse==endWord:
                                    found=1
                                stack2.add(parse)
                                all_bfs[parse].append(i)
                                levelVisited.add(parse)
            if found:
                break
            visited|=levelVisited
            stack=stack2
        ans=[]
        dfs(endWord,[])
        return ans

