class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        

        def findDays(cap):
            count = 0
            curr = 0
            for weight in weights:
                if curr + weight <= cap:
                    curr += weight
                else:
                    count+=1
                    curr = weight
            count += 1
            return count

        l = max(weights)
        r = sum(weights)

        while l < r:
            m = (l+r) // 2

            x = findDays(m)

            if x > days:
                l = m + 1
            else:
                r = m

        return l
 