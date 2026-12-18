class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        charSet = set(s)

        # for each char in charSet, what would be the max window size I can get?
        for i in charSet:
            l = 0
            count = 0 # track occurance for this substring

            for r in range(len(s)): 
                # track charset i count
                if s[r] == i:
                    count += 1
                
                # windowSize = r - l + 1

                # if it is not enough replacement, window needs to be shifted
                while (r - l + 1) - count > k:

                    # if the char itself is being removed, need to adjust the count
                    if s[l] == i:
                        count -= 1
                    l += 1
                
                res = max(res, r - l + 1)

        return res

                
