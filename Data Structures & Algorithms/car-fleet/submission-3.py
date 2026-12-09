class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        mixed = []

        for i in range(len(position)):
            mixed.append((position[i], speed[i]))

        mixed.sort(reverse=True)

        stk = []

        for tup in mixed:
            left = target - tup[0]
            its = (left / tup[1])
            stk.append(its)
            if len(stk) > 1:
                if stk[-1] <= stk[-2]:
                    stk.pop()
                    


        return len(stk)
    

