class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        currSum = 0
        l = 0
        r = 0

        n = len(nums)
        minLen = float('inf')
        while r < n:
            
            currSum += nums[r]

            if currSum >= target:
                while l < r and currSum - nums[l] >= target:
                    currSum -= nums[l]
                    l+=1
                if r-l+1 < minLen:
                    minLen = r-l+1

            r+=1

        return minLen if minLen != float('inf') else 0
                