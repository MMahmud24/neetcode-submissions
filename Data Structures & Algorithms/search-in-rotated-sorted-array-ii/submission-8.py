class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        l = 0
        r = len(nums) - 1


        while l <= r:
            m = (l+r) // 2
            right = nums[r]
            left = nums[l]
            middle = nums[m]
            if middle == target:
                return True

            if middle > left:
                if target < middle and target >= left:
                    r = m - 1
                else:
                    l = m + 1
            elif middle < left:
                if target > middle and target <= right:
                    l = m + 1
                else:
                    r = m - 1
            else:
                l+=1


        return False


