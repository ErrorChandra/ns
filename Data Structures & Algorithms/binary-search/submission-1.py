class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = l + ((r - l) // 2)
            midValue = nums[mid]

            if midValue == target:
                return mid
            
            if midValue < target:
                # go right side
                l = mid + 1 # why plus 1? we know mid is not it anyway
            else:
                # go left side
                r = mid - 1 # why minus 1? we know mid is not the target anyway

        # when not found
        return -1