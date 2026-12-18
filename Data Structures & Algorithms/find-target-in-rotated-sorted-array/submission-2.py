class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # intuition: binary search
        # variant: left index is the search point
        # if I can get the min, I can rotate, but that is compute costly
        # [3,4,5,6,1,2]
        # should I find the minimum first then do the regular binary search?

        # find min so we can split into two parts
        l = 0 # right side of l is always the lowest
        r = len(nums) - 1

        # [l,r)
        while l < r:
            mid = l + int((r-l) / 2)

            if nums[mid] >= nums[r]:
                # min is on the right side
                # 3,4,[5],6,1,2
                l = mid+1
            else:
                # min on the left side
                # 1,2,[3],4,5,6
                r = mid

        min = l # l index
        
        if nums[min] == target:
            return min

        # now we have min index, so we can splice the array and perform bin search
        lenOfNums = len(nums)        
        part1 = nums[0:min]
        part2 = nums[min:lenOfNums]

        # refactor this, but we feed
        if part1 and target >= part1[0] and target <= part1[-1]:
            return self.binSearch(part1, target, 0)
        elif part2 and target >= part2[0] and target <= part2[-1]:
            return self.binSearch(part2, target, min)
        return -1

    def binSearch(self, nums: List[int], target: int, offset: int) -> int:
        l = 0
        r = len(nums)-1

        while l <= r:
            mid = l + (r-l) // 2

            if nums[mid] == target:
                return mid + offset

            if nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1

        return -1