class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # multiple from the end to beginning except the first index,
        # then assign it to index i
        result = [0] * len(nums)
        
        if len(nums) == 1:
            return [0]

        # Standard O(n) without division using prefix and suffix products
        runningTotal = 1
        for i in range(len(nums)):
            result[i] = runningTotal
            runningTotal *= nums[i]

        runningTotal = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= runningTotal
            runningTotal *= nums[i]

        return result