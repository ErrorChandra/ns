class Solution:
    def findMin(self, nums: List[int]) -> int:
        # since this is sorted, we can still do the binary search
        # it just that the mid compared with left and right
        #  0 1 2 3 4 5
        # [3,4,5,6,1,2]

        # 0 5 = mid = 2 -> value 5. 3 > 5, 5 > 2 ->right side
        # l = mid (2), r stay
        # 2 5 = 2 + (5-2)/2 -> index 3 -> value 6. 

        # 6 > 5: true and 6 > 2: true -> lowest on the right side
        # l = mid -> 3, r stay

        # 3 5 = 3 + (5-3)/2 = 3 + 1 -> index 4 -> value 1
        # 1 > 3 false and 1 > 5 false -> lowest on the left side
        # l stay (3), r = mid -> 4
        # 3 4 = 3 + (4-3)/2 = 3 + 0 -> index 3 -> 6 (not right, return.)

        # edge case
        if len(nums) == 1:
            return nums[0]

        lowest = 1001
        lowestIndex = -1

        l = 0
        r = len(nums) - 1

        # if using left as checker, use inclusive
        while l < r:
            mid = l + int((r-l) /2)
            midValue = nums[mid]

            leftValue = nums[l]
            rightValue = nums[r]

            if midValue > rightValue:
                # lowest is on the right side
                l = mid + 1
            else:
                # lowest is on the left side
                r = mid

        # ??? practice on this variant
        return nums[l]