class TimeMap:
    # intuition: store it as dictionary, where the
    # key: the key itself
    # value: since timestamp is increase in order, append that tuple as [timestamp, value]


    def __init__(self):
        self.map = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.map:
            self.map[key].append((timestamp, value))
        else:
            self.map[key] = [(timestamp, value)]
        #print(self.map)

    def get(self, key: str, timestamp: int) -> str:
        if key in self.map:
            #search
            searchArray = self.map[key]
            
            l = 0 # must at least has one
            r = len(searchArray) - 1

            # binary search, find closest previous timestamp
            # each number cover that timestamp until next number
            # 1 3 5 7 9 10
            # given 5, return index 2
            # given 4, return index 2         
            #print(searchArray)
            result = ''
            while l <= r:
                mid = l + (r-l)//2

                timestampAtMid = searchArray[mid][0]
                
                # finding part
                if timestamp == timestampAtMid:
                    #print('exact', searchArray[mid][1])
                    return searchArray[mid][1]

                # shifting part
                if timestamp > timestampAtMid:
                    # timestamp must be right side
                    result = searchArray[mid][1]
                    l = mid + 1
                else:
                    # result must be on the left side
                    r = mid - 1
            return result
        else:
            # key not exist
            return ''
