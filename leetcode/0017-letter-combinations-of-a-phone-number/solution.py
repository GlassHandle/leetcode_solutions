class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits=="":
            return []
        a=["","","abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"]
        ans=[]
        for i in digits:
            ans.append(a[int(i)])
        result = [''.join(x) for x in product(*ans)]
        return result