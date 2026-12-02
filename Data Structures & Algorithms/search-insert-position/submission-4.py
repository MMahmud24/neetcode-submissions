class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l+r) // 2
            val = nums[m]

            if val < target:
                l = m + 1
            elif val > target:
                r = m - 1
            else:
                return m

        if target == nums[l] or target < nums[l]:
            return l
        else:
            return l + 1