class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if k == 0:
            return False
        k = min(len(nums), k+1)
        s = set()
        for i in range(k):
            s.add(nums[i])
        if len(s) < k:
            return True
        l = 0
        for i in range(k, len(nums)):
            s.remove(nums[l])
            l+=1
            if nums[i] in s:
                return True

            s.add(nums[i])

        return False