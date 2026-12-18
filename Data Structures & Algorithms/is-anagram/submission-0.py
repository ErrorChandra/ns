class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # loop first string
            # tally each char count
        tally = {};

        for i in s:
            if i in tally:
                tally[i] += 1;
            else:
                tally[i] = 1;
        # loop second string
        for i in t:
            # remove tally minus 1
            if i in tally:
                tally[i] -= 1;
            else:
                return False;

        # if tally is empty, it is anagram
        for i in tally:
            if tally[i] == 0:
                continue;
            else:
                return False;
        
        return True;