class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        
        d1 = defaultdict(int)
        for ch in s1:
            d1[ch] += 1


        n = len(s1)

        d2 = defaultdict(int)

        for i in range(n):
            ch = s2[i]
            d2[ch] += 1

        if d2 == d1:
            return True
        r = n
        l = 0
        while r < len(s2) and d2 != d1:
            left = s2[l]
            right = s2[r]
            d2[left] -= 1
            if d2[left] == 0:
                d2.pop(left)
            d2[right] += 1
            r+=1
            l+=1

        return d2 == d1