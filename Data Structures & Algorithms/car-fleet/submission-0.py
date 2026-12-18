class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # bruteforce way is to add the speed and simulate each iteration per t+1
        # however, the trick on this to calculate each car velocity and decide whether it will catch up to another car or not (because it will be counted as 1 anyway). If the time taken to reach (this is the velocity) is greater than car on the ahead position, there will be no way it can catch up.
        # timeTaken = (target - position) / car speed

        # we start by sorting the position from the high to low (closest to the finish line)
        cars = sorted(zip(position, speed), reverse=True)

        # init the slowest time
        slowest_time = 0

        fleet = 0
        for pos, spe in cars:
            timeTaken = (target - pos) / spe

            # check if this car never catch up to the car ahead of it
            if timeTaken > slowest_time:
                fleet += 1
                slowest_time = timeTaken
        return fleet
    
    

    
    
    