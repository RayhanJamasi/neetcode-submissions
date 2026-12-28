class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        smallest = float("inf")

        while left <= right:
            mid = math.floor((left + right) / 2)
            
            if nums[mid] < smallest:
                smallest = nums[mid]

            if nums[mid] < nums[right]:
                right = mid - 1
            else:
                left = mid + 1

        return smallest


        
            