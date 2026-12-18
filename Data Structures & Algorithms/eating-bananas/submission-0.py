class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # intuition: binary search finding out speed ranging from 1 to maxValue
        # eating simulation is calculated per speed: loop each pile: sum of (piles[x] / k)

        # ceil(1 / 10) -> 1 hour
        # ceil(4 / 10) -> 1 hour
        # ceil(3 / 10) -> 1 hour
        # ceil(2 / 10) -> 1 hour total is 4 hour (within 9 hours)

        # ceil(1 / 1) -> 1 hour
        # ceil(4 / 1) -> 4 hour
        # ceil(3 / 1) -> 3 hour
        # ceil(2 / 1) -> 2 hour total is 10 hour (beyond 9 hours)

        minHours = 1
        maxHours = 1000000000
        minSpeedResult = 1000000000

        while minHours <= maxHours:
            mid = int((minHours + maxHours) // 2)
            thisSpeedHours = self.calcThisSpeed(piles, mid, h)

            if thisSpeedHours > h:
                # too slow, mid point is the new min
                minHours = mid + 1
            else:
                # too fast, find the minimum
                maxHours = mid - 1
            
            if thisSpeedHours <= h:
                minSpeedResult = min(minSpeedResult, mid)

        return int(minSpeedResult)

    def calcThisSpeed(self, piles: List[int], speed: int, h: int) -> int:
        # eating simulation is calculated per speed: loop each pile: sum of (piles[x] / k)
        totalHours = 0

        for p in range(len(piles)):
            hoursThisPile = math.ceil(piles[p] / speed)
            totalHours += hoursThisPile
        
        # print(speed, totalHours)
        return totalHours
        
