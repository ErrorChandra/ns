class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}

        for i in range(len(nums)):
            # store where key: target - nums[i], value: index i
            # if when I iterate, I found my leftover, I return the index stored and current index
            diff = target - nums[i]
            d[diff] = i
        
        print(d)

        for i in range(len(nums)):
            diff = target - nums[i]
            
            check = d.get(nums[i], -1)

            if check != -1:
                if check != i:
                    return [i, check]