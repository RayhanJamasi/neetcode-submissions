class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        freq = {}

        for i, num in enumerate(nums):
            freq[num] = i

        for i, num in enumerate(nums):
            looking_for = target - num

            if looking_for in freq and freq[looking_for] != i:
                if i > freq[looking_for]: return [freq[looking_for], i]
                else: return [i, freq[looking_for]]

                