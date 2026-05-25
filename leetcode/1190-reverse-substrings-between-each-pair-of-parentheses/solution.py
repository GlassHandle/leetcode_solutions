class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack=[""]
        for i in s:
            print(stack)
            if i=="(":
                stack.append("")
            elif i==")":
                a=stack.pop()
                stack[-1]+=a[::-1]
            else:
                stack[-1]+=i
        return stack[0]