class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # monotonic stack pattern: the stack always in order
        # in this case, the stack always decreasing (not found warmer)

        res = [0] * len(temperatures)

        # the stack keep track the indices when temperature is colder
        stack = []
        stack.append(0)

        # loop each day, getting its index and value
        for i, temp in enumerate(temperatures):
            while len(stack) > 0 and temperatures[stack[-1]] < temp:
                # pop it
                top = stack.pop()
                res[top] = i - top
            
            # put the current temp to stack
            stack.append(i)
        
        return res
