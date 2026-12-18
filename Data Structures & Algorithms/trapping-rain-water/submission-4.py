class Solution:
    def trap(self, height: List[int]) -> int:
        # crucial key is on each position, trap water is depends on possibility of maximum 'tower' in its left and right
        # so we build prefix and suffix array where it holds the maximum of each position
        # from there, iterate the array by using this formula min(prefix[i], suffix[i]) - height[i]
        # to calculate prefix/suffix, on each index, it should just stop at this condition:
        # - found the end
        # - found lower height

        # edge case
        if len(height) <= 1:
            return 0

        prefix = [0] * len(height)
        suffix = [0] * len(height)

        # calculate prefix
        for i in range(len(height)):
            prefix[i] = height[i]
            for j in (i, len(height), 1):
                prefix[i] = max(prefix[i-1], height[i])
        
        # calculate suffix
        suffix[len(height) - 1] = height[len(height) - 1] # latest index array
        for i in range(len(height) - 2, 0, -1):
            suffix[i] = height[i]
            for j in (len(height) - 2, 0, -1):
                suffix[i] = max(suffix[i+1], height[i]) 
        suffix[0] = max(suffix[1], height[0]) # first index array

        #print(prefix)
        #print(suffix)
        
        total = 0
        # calculate prefix
        for i in range(len(height)):
            total += min(prefix[i], suffix[i]) - height[i]

        return total