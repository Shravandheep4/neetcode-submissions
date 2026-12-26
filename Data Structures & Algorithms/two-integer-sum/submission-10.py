class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}

        for idx, val in enumerate(nums):
            difference = target - val
            
            indices = hashmap.get(difference, [])
            indices.append(idx)
            hashmap[difference] = indices

            other_indices = hashmap.get(val)
            other_index = other_indices[0] if other_indices is not None else None

            if idx != other_index and other_index is not None:
                return [other_index, idx]

        
            