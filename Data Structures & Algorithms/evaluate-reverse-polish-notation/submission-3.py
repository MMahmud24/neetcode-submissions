import math 
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stk = []

        ops = {"+", "-", "*", "/"}

        for token in tokens:
            if token not in ops:
                stk.append(int(token))
            else:
                y = stk.pop()
                x = stk.pop()
                if token == "+":
                    stk.append(x+y)
                elif token == "*":
                    stk.append(x*y)
                elif token == "-":
                    stk.append(x-y)
                else:
                    stk.append(math.trunc(x/y))

        return stk[0]

''' 
17 5 

'''

