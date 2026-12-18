class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s) <= 1:
            return True

        left = 0
        right = len(s) - 1

        while left <= len(s) - 1 and not s[left].isalnum():
            left += 1

        while right >= 0 and not s[right].isalnum():
            right -= 1

        # loop until
        while left < right:
            if s[left].lower() == s[right].lower():
                left += 1
                # move the left to the right until I found the next alphanumeric
                while (left < right) and not s[left].isalnum():
                    left += 1
                    if left >= right:
                        # this is the end of what I can move
                        return True
                        
                # move the right to the left index until I found the next alphanumeric
                right -= 1
                while (right > left) and not s[right].isalnum():
                    right -= 1
                    if right <= left:
                        # this is the end of what I can move
                        return True
            else:
                return False # not a palindrome

        return True