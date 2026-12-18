class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)
        
        left = 0
        right = 0
        longest = 0
        tracker = {} # dictionary

        while right < len(s):
            while s[right] in tracker and tracker[s[right]] != 0 and left < right:
                tracker[s[left]] -= 1 # update as we go
                left += 1
            
            # increment
            if s[right] in tracker:
                tracker[s[right]] += 1
            else:
                tracker[s[right]] = 1

            longest = max(longest, right - left + 1)
            right += 1

        return longest