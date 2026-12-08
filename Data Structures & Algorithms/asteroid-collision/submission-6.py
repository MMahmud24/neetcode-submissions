class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        
        stk = []

        for x in asteroids:
            if not stk:
                stk.append(x)
            else:
                if x < 0:
                    stk.append(x)
                    while len(stk) > 1 and stk[-2] > 0:
                        top = stk.pop()
                        second = stk.pop()
                        if abs(top) > abs(second):
                            stk.append(top)
                        elif abs(top) == abs(second):
                            break
                        else:
                            stk.append(second)
                            break
                else:
                    stk.append(x)
        
        return stk