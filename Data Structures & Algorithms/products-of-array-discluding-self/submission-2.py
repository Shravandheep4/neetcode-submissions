class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        lbit = []
        rbit = []

        for i in nums:
            if not lbit: lbit.append(i)
            else: lbit.append(lbit[-1] * i)

        for i in nums[::-1]:

            if not rbit: rbit.append(i)
            else: rbit.append(rbit[-1] * i)
        
        rbit = rbit[::-1]

        output = []

        for i in range(len(nums)):

            if i < 1 :left_multiplier = 1
            else: left_multiplier = lbit[i - 1]
            
            if i >= len(nums) - 1: right_multiplier = 1
            else: right_multiplier = rbit[i + 1]

            output.append(left_multiplier * right_multiplier)

        return output

            
        