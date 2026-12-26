class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        output = nums.copy()
        hash_nums = {} 

        for i, num in enumerate(nums):
            hash_nums[num] = i  
                  
        for old, new in operations:
            if old in hash_nums:
                i = hash_nums[old]
                output[i] = new
                del hash_nums[old]
                hash_nums[new] = i
        return output