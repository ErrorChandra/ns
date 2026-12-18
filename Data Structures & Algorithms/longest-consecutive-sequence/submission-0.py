class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if 0 == len(nums):
            return 0

        if 1 == len(nums):
            return 1
        
        setNums = set()
        for i in range(len(nums)):
            setNums.add(nums[i])

        # compute heavy
        listNums = sorted(setNums)

        longest = 0
        consecutive = 1
        for i in range(1, len(listNums)):
            if listNums[i] == (listNums[i-1] + 1):
                consecutive += 1
            else:
                # chain is break
                longest = max(longest, consecutive)
                consecutive = 1
                
        longest = max(longest, consecutive)
        return longest