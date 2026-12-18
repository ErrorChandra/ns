class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count it as I loop from beginning to end
        # loop k times, finding the most occurance.

        countTracker: dict[int, int] = {}

        for i in range(len(nums)):
            currentNum = nums[i]
            if currentNum in countTracker:
                countTracker[currentNum] += 1
            else:
                countTracker[currentNum] = 1

        # sort them by values (since values itself is what we care about)
        countTracker = dict(sorted(countTracker.items(), key=lambda x: x[1], reverse=True))


        # return k number
        result = []
        for i in range(k):
            result.append(list(countTracker)[i])

        return result