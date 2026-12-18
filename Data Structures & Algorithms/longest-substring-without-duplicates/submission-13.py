class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # at least should have two chars
        if len(s) <= 1:
            return len(s)
            
        # have a dictionary of string and its count
        tracker = {}
        
        # left = first index
        left = 0
        # right = first index
        right = 0
        
        longest = 0

        # while right is within boundary of string
        while right < len(s):
            while s[right] in tracker and tracker[s[right]] > 0 and left < right:
                tracker[s[left]] -= 1 # on each move, update the tracker
                left += 1
                
            if s[right] not in tracker:
                tracker[s[right]] = 1
            else:
                tracker[s[right]] += 1
                

            # at this point, this is no duplicate
            longest = max(longest, right - left + 1)

            # move right pointer to the right and keep checking if it is already seen
            right += 1
        return longest