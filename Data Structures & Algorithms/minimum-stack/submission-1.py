class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        # trick: minVal = min(val, self.minStack[-1] if minStack else val)

        if len(self.minStack) != 0:
            if self.minStack[-1] > val:
                # new low
                self.minStack.append(val)
            else:
                # top is still lowest
                self.minStack.append(self.minStack[-1])
        else:
            # first item to push
            self.minStack.append(val)

    def pop(self) -> None:
        # need to care about the min
        self.minStack.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
        
