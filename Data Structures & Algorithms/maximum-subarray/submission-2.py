class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        # maximum = float("-inf")
        # curr_max = 0
        # left = 0
        right = 0

        curr_max = nums[0]
        maximum = nums[right]
        right += 1

        while right < len(nums):
            
            if curr_max + nums[right] < nums[right]:
                curr_max = nums[right]

            else:
                curr_max += nums[right]

            if curr_max > maximum:
                maximum = curr_max

            right += 1

        return maximum


