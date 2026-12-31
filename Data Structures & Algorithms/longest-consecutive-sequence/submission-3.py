class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hashset = set()
        starting_sequence = []

        for i in nums:
            hashset.update({i})

        for i in hashset:
            
            if i-1 not in hashset:
                starting_sequence.append(i)

        max_longest_sequence = 0
        
        for i in starting_sequence:
            
            longest_sequence = 1
            starting_value = i

            while starting_value + 1 in hashset:
                longest_sequence +=1
                starting_value +=1

            max_longest_sequence = max(max_longest_sequence, longest_sequence)

        return max_longest_sequence