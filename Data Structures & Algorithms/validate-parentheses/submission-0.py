class Solution:
    def isValid(self, s: str) -> bool:
        # odd
        if len(s) % 2 != 0:
            return False
        
        pair = {
            ')': '(',
            '}': '{',
            ']': '[',            
        }

        stack = []

        for c in s:
            # opening
            if c == '(' or c == '[' or c == '{':
                stack.append(c)
            
            # closing
            if c in pair:
                if len(stack) == 0:
                    # direct close is invalid
                    return False
                
                top = stack[-1] # if this is '('
                expectingPair = pair[c] # this will be ')'

                if top == expectingPair:
                    stack.pop() # match the expecting, close it up
                else:
                    # not match
                    return False
        
        # at the end, stack should be empty, if leftover, means it is not valid
        return len(stack) == 0