class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        # use sliding window to count the occurance.

        s1Count = [0] * 26
        s2Count = [0] * 26

        # init the first window of length s1.
        # in example, 3: 0, 1, 2
        for c in range(len(s1)):
            s1Count[ord(s1[c])- ord('a')] += 1
            s2Count[ord(s2[c])- ord('a')] += 1

        # when match is 26, it means all is has permutation
        matches = 0

        # init matches for all chars
        for i in range(26): # 0 to 25
            if s1Count[i] == s2Count[i]:
                matches += 1


        # initial window left pointer, this will moved as the window shift
        left = 0

        # loop the entire window using 'right' side of s2,
        # add s2 first, then check if s1 has the same
        # this is one more index after initial. [0, 7] (3, 4, 5, 6)
        for r in range(len(s1), len(s2)):
            # each time, we check if it is already match
            if matches == 26:
                return True
            
            # get index number representative because this will be used multiple times
            index = ord(s2[r]) - ord('a')

            # always add the count for tracker
            s2Count[index] += 1

            # now we can compare if this match to s1
            if s2Count[index] == s1Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                # this is counter, where it used to be matched, but now it is not, we have to decrease the count
                matches -= 1

            # when we leave the window, also consider the match changes
            leftIndex = ord(s2[left]) - ord('a')
            s2Count[leftIndex] -= 1

            if s2Count[leftIndex] == s1Count[leftIndex]:
                matches += 1
            elif s1Count[leftIndex] - 1 == s2Count[leftIndex]:
                # now, what it used to be matched, but leaving,
                # it will be not match anymore
                matches -= 1
            
            # always move one window along with r index too
            left += 1
        
        return matches == 26

            

                

        

        

