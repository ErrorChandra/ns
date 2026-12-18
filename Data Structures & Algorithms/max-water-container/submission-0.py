class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # brute force: calculate each possibilities
        # loop twice (n2): best of (diff x min of two tower)

        # set two pointer begin and end
        # find the area, keep track the max
        # move toward the middle for the smaller height
        # if equal, just pick one
        left = 0
        right = len(heights) - 1

        answer = 0
        while left < right:
            area = ((right - left)) * min(heights[right], heights[left])
            answer = max(answer, area)

            if heights[left] >= heights[right]:
                right -= 1 # move toward middle
            else:
                left += 1 # move toward middle

        return answer 