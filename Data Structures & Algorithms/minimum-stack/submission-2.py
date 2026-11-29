class MinStack:

    def __init__(self):
        self.minV = []
        self.stack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minV or self.stack[self.minV[-1]]> val:
            self.minV.append(len(self.stack)-1)

    def pop(self) -> None:
        if self.minV[-1] == len(self.stack)-1:
            self.minV = self.minV[:-1]
        self.stack= self.stack[:-1]



    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        if not self.minV:
            return None
        return self.stack[self.minV[-1]]
