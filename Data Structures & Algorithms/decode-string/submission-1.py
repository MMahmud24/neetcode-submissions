class Solution:
    def decodeString(self, s: str) -> str:
        
        num_stk = []
        stk = []

        for i, ch in enumerate(s):
            if ch.isdigit():
                if s[i-1].isdigit():
                    continue
                else:
                    num_to_append = []
                    while s[i].isdigit():
                        num_to_append.append(s[i])
                        i+=1
                    num_stk.append(int("".join(num_to_append)))
            elif ch == "]":
                num = num_stk.pop()
                string = []
                while stk[-1] != '[':
                    string.append(stk.pop())
                stk.pop() # pop off [

                for i in range(num):
                    for i in range(len(string) -1, -1, -1):
                        stk.append(string[i])
            else:
                stk.append(ch)

        return "".join(stk)

            