class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        num_map = {}
        val_need = 0

        for i in range(len(nums)):
            num_map[nums[i]] = i
        
        for i in range(len(nums)):
            val_need = target - nums[i]
            if val_need in num_map and num_map[val_need] != i:
                found_index = num_map[val_need]
                if i > found_index:
                    ret_list = [found_index, i]
                else:
                    ret_list = [i, found_index]
                return ret_list