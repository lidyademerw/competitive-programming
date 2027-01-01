class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        for i in s:
            if i!="]":
                stack.append(i)
            else:
                res=""
                while stack[-1]!="[":
                    res=stack.pop() + res
                stack.pop()
                k=""
                while stack and stack[-1].isdigit():
                    k=stack.pop() + k
                stack.append(int(k)*res)
        return "".join(stack)


        