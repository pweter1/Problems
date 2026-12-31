class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        h_map = {}

        for n in range(len(nums)):
            diff = target - nums[n]
            if diff in h_map:
                return [h_map[diff], n]
            h_map[nums[n]] = n
