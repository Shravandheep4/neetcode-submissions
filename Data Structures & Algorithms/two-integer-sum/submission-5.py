class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}

        for i,val in enumerate(nums):
            hashmap[target - val] = i

        print(hashmap)

        for idx,i in enumerate(nums):
            
            other_index = hashmap.get(i)

            if idx != other_index and other_index is not None:
                return [idx, other_index]

        
            