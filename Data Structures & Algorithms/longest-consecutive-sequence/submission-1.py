class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0

        for num in numsSet:
            # check if -1 does not exist (meaning it is the entry point)
            if num-1 not in numsSet:
                length = 1
                while num + length in numsSet:
                    length += 1
                
                longest = max(longest, length)

        return longest