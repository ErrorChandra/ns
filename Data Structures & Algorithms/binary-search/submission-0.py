class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        # always using <= for binary search because l and r is candidate
        while l <= r:
            # important to add the l for the right side, using mid will always land to the left side
            midIndex = l + int((r - l) / 2)
            midValue = nums[midIndex]

            if midValue == target:
                return midIndex

            if midValue > target:
                r = midIndex - 1 # no need to check midIndex because it is not the one
            else:
                l = midIndex + 1 # no need to check midIndex because it is not the one

        return -1