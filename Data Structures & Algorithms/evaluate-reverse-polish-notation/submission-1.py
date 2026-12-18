class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # using stack
        # loop through list
        #   if encounter integer, push
        #   if encounter operators, pop two, perform operation, push back

        stack = []

        for c in tokens:
            if c == '+':
                first = stack.pop()
                second = stack.pop()
                stack.append(first + second)
            elif c == '-':
                first = stack.pop()
                second = stack.pop()
                
                # order matters
                stack.append(second - first)
            elif c == '*':
                first = stack.pop()
                second = stack.pop()
                stack.append(first * second)
            elif c == '/':
                first = stack.pop()
                second = stack.pop()

                # order matter
                result = second / first

                stack.append(int(result))
                
            else:
                stack.append(int(c))

        return stack[-1]
                    