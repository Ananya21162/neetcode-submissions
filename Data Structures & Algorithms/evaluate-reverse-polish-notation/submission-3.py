class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = set(['+', '-', '*', '/'])
        for i in range(len(tokens)):
            if tokens[i] in ops:
                second = stack.pop()
                first = stack.pop()
                if tokens[i] == "+":
                    stack.append(int(first)+int(second))
                elif tokens[i] == "-":
                    stack.append(int(first)-int(second))
                elif tokens[i] == "*":
                    stack.append(int(first)*int(second))
                else:
                    stack.append(int(first)/int(second))
            else:
                stack.append(tokens[i])
        return int(stack[0])
                
