class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0] * len(nums)

        # going forward
        runningTotal = 1
        for i in range(len(nums)):
            result[i] = runningTotal
            runningTotal *= nums[i]
            
        runningTotal = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= runningTotal
            runningTotal *= nums[i]

        return result