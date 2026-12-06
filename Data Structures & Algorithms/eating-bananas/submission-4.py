class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def hours(i):
            hours = 0

            for pile in piles:
                hours += math.ceil(pile / i)
            
            return hours

        l = 1
        r = max(piles)

        while l < r:
            m = (l+r) // 2
            x = hours(m)

            if x < h:
                r = m
            elif x > h:
                l = m + 1
            else:
                r = m


        return l