class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result: dict[str, list[str]] = {}

        for i in range(len(strs)):
            sortedWord = "".join(sorted(strs[i]))
            if sortedWord in result:
                result[sortedWord].append(strs[i])
            else:
                result[sortedWord] = [strs[i]]

        return list(result.values())


        # approach 1:
        # loop through each word
            # sort the word
            # have the sorted word as key, the word itself as value
            # add it to dictionary, append the list of words
        # return group by key