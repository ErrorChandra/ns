class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # this solution using minheap instead of sorting the count dictionary
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        # keep push using heap, only limit to k item
        heap = []
        for c in count.keys():
            # heapq is the tool
            # tuple (count, num value).
            heapq.heappush(heap, (count[c], c))

            # always limit to k
            if len(heap) > k:
                # pop (the top should be always the smallest one - min)
                heapq.heappop(heap)
        
        # get the array result
        res = []
        for r in range(k):
            theTuple = heapq.heappop(heap)
            
            # construct the value that is max occurance
            res.append(theTuple[1])
        
        return res