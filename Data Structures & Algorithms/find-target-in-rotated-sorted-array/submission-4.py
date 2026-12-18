class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # this one is straight forward, we just adjusting the mid as we go
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            # check as we go
            if nums[mid] == target:
                return mid

            # check whether target is on the right or left (regardless the pivot)
            # check if right is greater or not
            if nums[mid] <= nums[r]:
                # right side is sorted,
                # use mid - target - right to narrow down
                if nums[mid] <= target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
            else:
                # left side is sorted
                # use left - target - mid to narrow down
                if nums[l] <= target <= nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1

        return -1