class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        hashmap = {}

        for i in nums:
            
            duplicate = hashmap.get(i)
            if duplicate is not None:
                return True
            
            hashmap[i] = 1
        
        return False