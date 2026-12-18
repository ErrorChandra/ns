class Solution:

    def encode(self, strs: List[str]) -> str:
        # init the string for return
        encodedString = ""

        if len(strs) == 0:
            return ""

        # loop through strs array,
        # on each string, count how many characters
        # insert to the array, the count (can be 0), and its string
        for i in range(len(strs)):
            charCount = len(strs[i])
            encodedString += str(charCount) + "#"
            encodedString += strs[i]

        # return string
        print(encodedString)
        return encodedString

    def decode(self, s: str) -> List[str]:
        # init the list of string array
        decodedList = []

        if s is "":
            return []

        # loop through entire string
        # grab the first characters and convert to integer. This is the number of characters
        # grab next characters according to the number of char
        # append to the list of string array
        i = 0
        while i < len(s):
            # parse single quote char count
            charCountString: str = ""

            while s[i] != "#":
                charCountString += s[i]
                i += 1
            print(charCountString)
            charCount = int(charCountString)
            i += 1

            theString = ""
            for j in range(charCount):
                theString += s[i]
                i += 1

            decodedList.append(theString)

        # return the list of string
        return decodedList