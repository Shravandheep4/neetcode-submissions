class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}

        for idx, val in enumerate(nums):

            other_index = hashmap.get(val)

            hashmap[target - val] = idx

            if other_index is not None:
                return [other_index, idx]

        
            