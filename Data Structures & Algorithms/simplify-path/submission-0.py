class Solution:
    def simplifyPath(self, path: str) -> str:
        
        arr = path.split("/")

        stk = []

        periods = {".", ".."}

        for x in arr:
            if not x:
                continue
            else:
                if x not in periods:
                    stk.append("/")
                    stk.append(x)
                else:
                    if x == ".." and len(stk) > 1:
                        stk.pop()
                        stk.pop()
        if not stk:
            return "/"
        result = "".join(stk)
        return result
