class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = set()

        # loop from first index to third from the last
        for i in range(len(nums)-2):
            first = nums[i];
            
            # find the two sum
            target = nums[i] * -1
            matchTarget = self.twoSum(nums, i+1, len(nums)-1, target)
            # print(matchTarget)
            for match in matchTarget:
                result.add((nums[i], match[0], match[1])) # tuple of 3

        #remove duplicate triplets
        answerAsList = [list(r) for r in result]
        return answerAsList

    def twoSum(self, nums: List[int], left: int, right: int, target: int) -> List[int]:
        results: List[List[int]] = []

        while left < right:
            total = nums[left] + nums[right]
            if total == target:
                results.append([nums[left], nums[right]])
                right -= 1 # need to move regardless, otherwise it will be infinite loop
            elif total < target:
                left += 1
            elif total > target:
                right -= 1

        return results