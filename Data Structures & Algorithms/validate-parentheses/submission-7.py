class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open = set(['(','{','['])
        for v in s:
            if v in open:
                stack.append(v)
            else:
                if stack and (v == ")" and stack[-1] == "(" or v == "]" and stack[-1] == '[' or v == "}" and stack[-1] == '{'):
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        return True
